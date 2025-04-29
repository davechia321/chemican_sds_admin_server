import os

import logging
from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.middleware.cors import CORSMiddleware

from app.api.api_v1.api import api_router
from app.api.middleware.access_log import AccessLogMiddleware
from app.core.config import settings
from app.tracing import setup_tracing

docs_url = f"{settings.API_SERVER_PATH_PREFIX}/docs"
redoc_url = f"{settings.API_SERVER_PATH_PREFIX}/redoc"
openapi_url = f"{settings.API_SERVER_PATH_PREFIX}/openapi.json"

if os.getenv("ENV") == "prod" or os.getenv("ENV") == "stg":
    redoc_url = None
    docs_url = None
    openapi_url = None

app = FastAPI(
    title=settings.PROJECT_NAME,
    docs_url=docs_url,
    redoc_url=redoc_url,
    openapi_url=openapi_url,
)

app = FastAPI()


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    exc_str = f"{exc}".replace("   ", " ")
    logging.error(f"{request}: {exc_str}")
    content = {"status_code": 10422, "message": exc_str, "data": None}
    return JSONResponse(
        content=content, status_code=status.HTTP_422_UNPROCESSABLE_ENTITY
    )


# Set all CORS enabled origins
if settings.BACKEND_CORS_ORIGINS:
    origins = [str(origin).rstrip('/') for origin in settings.BACKEND_CORS_ORIGINS]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Set middleware for access logging
if settings.ENV in ["stg", "prod"]:
    app.add_middleware(AccessLogMiddleware)

app.include_router(api_router, prefix=settings.API_SERVER_PATH_PREFIX)

# tracing
if settings.ENV in ["stg", "prod"]:
    setup_tracing(app)