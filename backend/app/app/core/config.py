import os
import secrets
from typing import Any, Dict, List, Optional, Union

from pydantic import (AnyHttpUrl, EmailStr, PostgresDsn,
                      field_validator, ValidationInfo)
from pydantic_settings import BaseSettings
from sqlalchemy import engine


class Settings(BaseSettings):
    ENV: str
    ORIGIN_URL: str
    ADMIN_FRONTEND_URL: str = "http://localhost:8080"
    API_SERVER_PATH_PREFIX: str = "/api/v1"
    API_SERVER_HOST: AnyHttpUrl
    OKTA_LOGIN_PATH_PREFIX: str = "/api/v1"
    OKTA_LOGIN_URL: AnyHttpUrl
    SECRET_KEY: str = secrets.token_urlsafe(32)

    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = []

    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    def assemble_cors_origins(cls, v: Union[str, List[str]],) -> Union[List[str], str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)

    PROJECT_NAME: str
    
    # dbt Preview Cloud Function settings
    DBT_PREVIEW_CLOUD_FUNCTION_URL: Optional[str] = None

    SDS_SCAN_DB_HOST: str
    SDS_SCAN_DB_USER_NAME: str
    SDS_SCAN_DB_PASSWORD: str
    SDS_SCAN_DB_DATABASE: str
    SDS_SCAN_DB_DRIVER_NAME: Optional[str] = None
    SDS_SCAN_DB_PORT: Optional[str] = None
    SDS_SCAN_DB_SOCKET_DIR: Optional[str] = None
    SDS_SCAN_DB_CONNECTION_NAME: Optional[str] = None

    SQLALCHEMY_DATABASE_URI: Optional[PostgresDsn] = None

    @field_validator("SQLALCHEMY_DATABASE_URI", mode="before")
    def assemble_db_connection(cls, v: Optional[str], values: ValidationInfo,) -> Any:
        if isinstance(v, str):
            return v
        if (
            os.getenv("ENV", "development") == "development"
            or os.getenv("ENV", "development") == "test"
        ):
            return PostgresDsn.build(
                scheme="postgresql",
                username=values.data.get("SDS_SCAN_DB_USER_NAME"),
                password=values.data.get("SDS_SCAN_DB_PASSWORD"),
                host=values.data.get("SDS_SCAN_DB_HOST"),
                path=f"{values.data.get('SDS_SCAN_DB_DATABASE') or ''}",
            )
        elif (
            os.getenv("ENV", "development") == "stg"
            or os.getenv("ENV", "development") == "preview"
            or os.getenv("ENV", "development") == "prod"
        ):
            url = engine.url.URL.create(
                drivername=os.getenv("SDS_SCAN_DB_DRIVER_NAME", ""),
                username=os.getenv("SDS_SCAN_DB_USER_NAME", ""),
                password=os.getenv("SDS_SCAN_DB_PASSWORD", ""),
                database=os.getenv("SDS_SCAN_DB_DATABASE", ""),
                host=os.getenv("SDS_SCAN_DB_HOST", ""),
                port=os.getenv("SDS_SCAN_DB_PORT", ""),
                query={
                    "unix_sock": f"""{
                            os.getenv("SDS_SCAN_DB_SOCKET_DIR", "")
                        }/{
                            os.getenv("SDS_SCAN_DB_CONNECTION_NAME", "")
                        }/.s.PGSQL.5432"""
                },
            )
            return str(url)
        else:
            return PostgresDsn.build(
                scheme="postgresql",
                usenamer=values.data.get("SDS_SCAN_DB_USER_NAME"),
                password=values.data.get("SDS_SCAN_DB_PASSWORD"),
                host=values.data.get("SDS_SCAN_DB_HOST"),
                path=f"{values.data.get('SDS_SCAN_DB_DATABASE') or ''}",
            )

    EMAILS_FROM_EMAIL: Optional[EmailStr] = None
    EMAILS_FROM_NAME: Optional[str] = None

    @field_validator("EMAILS_FROM_NAME")
    def get_project_name(cls, v: Optional[str], values: Dict[str, Any]) -> str:
        if not v:
            return values["PROJECT_NAME"]
        return v

    EMAIL_RESET_TOKEN_EXPIRE_HOURS: int = 48

    FIRST_SUPERUSER: EmailStr
    FIRST_SUPERUSER_PASSWORD: str
    FIRST_SUPERUSER_COMPANY_UUID: str

    SDS_GOLANG_API: str

    SLACK_WEBHOOK_URL_SDS: str
    SLACK_WEBHOOK_URL_REGISTRATION: str
    SLACK_WEBHOOK_URL_PLAN: str
    SLACK_WEBHOOK_URL_LOG: str
    SLACK_WEBHOOK_URL_INQUIRY: str
    SLACK_WEBHOOK_URL_GENERAL_CHANNEL: str
    SLACK_WEBHOOK_URL_DYNAMIC_LIST: str

    STRIPE_SECRET_KEY: str

    AWS_SES_REGION: str
    AWS_SES_ACCESS_KEY: str
    AWS_SES_SECRET_KEY: str

    GOOGLE_STORAGE_BUCKET: str

    BOT_USER_UUID: str

    PDF_ANALYSIS_CLOUD_TASKS_PROJECT_ID: str
    PDF_ANALYSIS_CLOUD_TASKS_LOCATION: str
    PENDING_PDFANALYSIS_QUEUE_NAME: str
    PDF_ANALYSIS_EXECUTION_URL: str

    # Access log middleware
    ACCESS_LOG_BATCH_SIZE: int = 100
    ACCESS_LOG_BATCH_INTERVAL: int = 10  # sec
    ACCESS_LOG_SHUTDOWN_TIMEOUT: int = 10  # sec
    ACCESS_LOG_PUBSUB_TOPIC_ID: Optional[str] = None
    GOOGLE_CLOUD_PROJECT_ID: Optional[str] = None

    # tracing
    OTEL_EXPORTER_OTLP_ENDPOINT: Optional[str] = None

    OKTA_CLIENT_ID: str
    OKTA_ISSUER: str
    OKTA_AUDIENCE: str
    OKTA_API_KEY: str

    OKTA_GROUP_ID_ADMIN: List[str] = []
    OKTA_GROUP_ID_ASSISTANT: List[str] = []
    OKTA_GROUP_ID_SUPERVISOR: List[str] = []
    OKTA_GROUP_ID_MANAGER: List[str] = []

    @field_validator("OKTA_GROUP_ID_ADMIN", mode="before")
    def assemble_okta_group_id_admin(cls, v: Union[str, List[str]],) -> Union[List[str], str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)

    @field_validator("OKTA_GROUP_ID_ASSISTANT", mode="before")
    def assemble_okta_group_id_assistant(cls, v: Union[str, List[str]],) -> Union[List[str], str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)

    @field_validator("OKTA_GROUP_ID_SUPERVISOR", mode="before")
    def assemble_okta_group_id_supervisor(cls, v: Union[str, List[str]],) -> Union[List[str], str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)

    @field_validator("OKTA_GROUP_ID_MANAGER", mode="before")
    def assemble_okta_group_id_manager(cls, v: Union[str, List[str]],) -> Union[List[str], str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)

    # BigQuery settings
    GOOGLE_CLOUD_BIGQUERY_SERVICE_ACCOUNT: str
    BIGQUERY_DESTINATION_DATASET_ID: str
    BIGQUERY_DESTINATION_TABLE: str  
    BIGQUERY_SERVICE_ACCOUNT_NAME: str
    BIGQUERY_NODE: str
    
    # Cloud Function settings for dbt execution
    DBT_CLOUD_FUNCTION_URL: Optional[str] = None

    class Config:
        case_sensitive = True


settings = Settings()
