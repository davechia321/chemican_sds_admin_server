import io
import time
import logging
from typing import Optional
import asyncio
import aiohttp
import fastavro
from fastapi import FastAPI, Request, Response
from jose import jwt
from pydantic import ValidationError
from contextlib import asynccontextmanager
from starlette.middleware.base import BaseHTTPMiddleware
from fastavro.validation import validate
from gcloud.aio.pubsub import PubsubMessage, PublisherClient

from app import crud, models
from app.db.session import SessionLocal
from app.api.middleware.access_log_schema import schema
from app.core.config import settings
from app.plugin.cloud_logger import CloudLogger

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("AccessLogMiddleware")

BATCH_SIZE = settings.ACCESS_LOG_BATCH_SIZE
BATCH_INTERVAL = settings.ACCESS_LOG_BATCH_INTERVAL
SHUTDOWN_TIMEOUT = settings.ACCESS_LOG_SHUTDOWN_TIMEOUT
PROJECT_ID =settings.GOOGLE_CLOUD_PROJECT_ID
PUBSUB_TOPIC_ID = settings.ACCESS_LOG_PUBSUB_TOPIC_ID

cloud_logger = CloudLogger()
queue: asyncio.Queue = asyncio.Queue()
shutdown_event = asyncio.Event()

class AccessLogMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)

    def serialize_avro(self, record, schema):
        bytes_writer = io.BytesIO()
        fastavro.schemaless_writer(bytes_writer, schema, record)
        return bytes_writer.getvalue()

    async def dispatch(self, request: Request, call_next) -> Response:
        # Skip OPTIONS requests
        if request.method == "OPTIONS":
            return await call_next(request)

        start_time = time.time()

        # After executing call_next, you can no longer read the body using
        # request.json(), so it needs to be done beforehand.
        body = None
        if request.method in ["POST", "PUT", "PATCH"] and request.headers.get("content-type") == "application/json":
            body = await request.json()  # Get the body as dict
            body = str(body)  # Convert to string

        # Get user_id from token, This token is Okta access token, no company_id.
        user_id = None
        if request.headers.get("authorization"):
            token_parts = request.headers.get("authorization").split(" ")
            if len(token_parts) == 2 and token_parts[0] == "Bearer" and len(token_parts[1]) > 0:
                token = token_parts[1]
                try:
                    payload = jwt.decode(
                        token, "no-verify", options={"verify_signature": False, "verify_aud": False, "verify_jti": False}
                    )
                    user_email = payload.get("sub")
                    user_id = get_user_id(user_email)
                except jwt.ExpiredSignatureError as e:
                    print(e)
                except (jwt.JWTError, ValidationError) as e:
                    print(e)
        
        response: Response = await call_next(request)

        process_time = int((time.time() - start_time) * 1_000_000)  # microsec
        request_size = request.headers.get("content-length", 0)
        response_size = response.headers.get("content-length", 0)
        route = (request.scope.get('root_path', '') +
                 request.scope.get('path', '')) or None

        log_entry = {
            "timestamp": int(time.time() * 1_000_000),
            "id": None,
            "traceId": None,
            "ip": request.client.host,
            "userAgent": request.headers.get("user-agent"),
            "method": request.method,
            "route": route,
            "path": request.url.path,
            "body": body,
            "query": str(request.query_params),
            "status": response.status_code,
            "duration": process_time,
            "requestSize": int(request_size) if request_size else None,
            "responseSize": int(response_size) if response_size else None,
            "userId": user_id,
            "companyId": None,
        }

        if validate(log_entry, schema):
            # Serialize to Avro
            serialized_data = self.serialize_avro(log_entry, schema)
            await queue.put(serialized_data)
        else:
            cloud_logger.log("error", "Log entry validation failed")

        return response

def get_user_id(user_email: str)-> Optional[str]:
    with SessionLocal() as db:
        user = crud.admin_user.get_by_email(db, email=user_email)
        if user:
            return user.uuid
        else:
            return None
    

async def start_log_processing():
    cloud_logger.log(
        "info", "api/middleware/access_log: Starting log batch processor...")
    task = asyncio.create_task(log_batch_processor())
    return task


async def log_batch_processor():
    async with aiohttp.ClientSession() as session:
        pubsub_client = PublisherClient(session=session)
        topic = pubsub_client.topic_path(PROJECT_ID, PUBSUB_TOPIC_ID)
        while not shutdown_event.is_set() or not queue.empty():
            try:
                # batch processing of queued logs
                batch_size = min(queue.qsize(), BATCH_SIZE)
                batch = []
                for _ in range(batch_size):
                    log_entry = await queue.get()
                    batch.append(PubsubMessage(data=log_entry))
                if batch:
                    await pubsub_client.publish(topic, batch)
                await asyncio.sleep(BATCH_INTERVAL)
            except Exception as e:
                cloud_logger.log("error", f"Error in log batch processor: {e}")


async def shutdown_processing(task):
    shutdown_event.set()
    try:
        await asyncio.wait_for(task, SHUTDOWN_TIMEOUT)
    except asyncio.TimeoutError:
        cloud_logger.log(
            "error",
            "api/middleware/access_log: Shutdown timeout reached",
        )

    while not queue.empty():
        cloud_logger.log(
            "info",
            "api/middleware/access_log: Processing remaining log entries before shutdown...",
        )
        await log_batch_processor()


@asynccontextmanager
async def lifespan(_: FastAPI):
    task = None
    try:
        task = asyncio.create_task(start_log_processing())
        yield
    except Exception as e:
        cloud_logger.log("error", f"Error in lifespan context: {e}")
    finally:
        if task:
            await shutdown_processing(task)
