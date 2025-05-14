import pytest
import asyncio
import io
import fastavro
import datetime
from fastapi import FastAPI
from jose import jwt
from starlette.testclient import TestClient

from app.api.middleware.access_log import (
    AccessLogMiddleware,
    shutdown_processing,
    start_log_processing,
    queue,
)

from app.api.middleware.access_log_schema import schema

def make_jwt_token(user_email: str) -> str:
    now = int(datetime.datetime.now().timestamp())
    return jwt.encode({"sub": user_email, "iss": "iss", "iat":now, "exp": now + 200, "nbf": now}, "test-key")

@pytest.fixture
def test_app():
    app = FastAPI()
    app.add_middleware(AccessLogMiddleware)
    return app


@pytest.fixture
def test_client(test_app):
    return TestClient(test_app)

@pytest.mark.asyncio
@pytest.mark.parametrize(
    ["method", "path", "status_code", "content_type", "body", "authorization", "user_email"],
    [
        ("POST", "/example", 404, "application/json", {"message": "test"}, f"Bearer {make_jwt_token('valid@example.com')}", "valid@example.com"),
        ("POST", "/example", 404, "application/json", {"message": "test"}, f"Bearer {make_jwt_token('invalid@example.com')}", "invalid@example.com"),
        ("POST", "/example", 404, "application/json", {"message": "test"}, "", ""),
        ("POST", "/example", 404, "application/json", {"message": "test"}, "Bearer", "")
    ],
    ids=[
        "GET request with authorization header and user exists",
        "GET request with authorization header and user does not exist",
        "GET request without authorization",
        "GET request invalid authorization",
    ])
async def test_access_log_middleware(test_app, mocker, method, path, status_code, content_type, body, authorization, user_email):
    
    # NOTE, middleware 内部のDBアクセスはdependency injectionができず、worker_idによるDB接続先の切り替えができないためモックにする。
    mocker.patch("app.api.middleware.access_log.get_user_id", side_effect=lambda email: "user_id" if email == "valid@example.com" else None)
    
    with TestClient(test_app) as client:
        headers = {"content-type": content_type}
        if authorization:
            headers["authorization"] = authorization
        response = client.request(method=method, url=path, json=body, headers=headers)


    log_entry_binary = await queue.get()
    f = io.BytesIO(log_entry_binary)
    f.seek(0)
    log_entry = fastavro.schemaless_reader(f, schema)
    
    assert log_entry["method"] == method
    assert log_entry["status"] == status_code
    assert log_entry["path"] == path
    assert "body" in log_entry
    assert "duration" in log_entry
    if user_email == "valid@example.com":
        assert log_entry["userId"] == "user_id"
        assert log_entry.get("companyId") is None
    else:
        assert log_entry.get("userId") is None
        assert log_entry.get("companyId") is None

@pytest.mark.asyncio
async def test_shutdown_processing():
    await queue.put({"message": "testdata"})

    task = start_log_processing()

    await shutdown_processing(task)
    assert queue.empty()
