from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.cors import CORSMiddleware

from app.api.api_v1.api import api_router
from app.core.config import settings

import os

docs_url = f"{settings.API_SERVER_PATH_PREFIX}/docs"
redoc_url = f"{settings.API_SERVER_PATH_PREFIX}/redoc"
openapi_url = f"{settings.API_SERVER_PATH_PREFIX}/openapi.json"

if (
    os.getenv("ENV") == "prod"
    or os.getenv("ENV") == "test-env"
    or os.getenv("ENV") == "stg"
):
    redoc_url = None
    docs_url = None
    openapi_url = None

app = FastAPI(
    title=settings.PROJECT_NAME,
    docs_url=docs_url,
    redoc_url=redoc_url,
    openapi_url=openapi_url,
)

# Set all CORS enabled origins
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

app.include_router(api_router, prefix=settings.API_SERVER_PATH_PREFIX)
