import os
import secrets
from typing import Any, Dict, List, Optional, Union

from pydantic import (AnyHttpUrl, BaseSettings, EmailStr, HttpUrl, PostgresDsn,
                      validator)
from sqlalchemy import engine


class Settings(BaseSettings):
    ENV: str
    ORIGIN_URL: str
    API_SERVER_PATH_PREFIX: str = "/api/v1"
    API_SERVER_HOST: AnyHttpUrl
    SECRET_KEY: str = secrets.token_urlsafe(32)
    # 60 minutes * 24 hours = 1 days
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = []

    @validator("BACKEND_CORS_ORIGINS", pre=True)
    def assemble_cors_origins(cls, v: Union[str, List[str]],) -> Union[List[str], str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)

    PROJECT_NAME: str
    SENTRY_DSN: Optional[HttpUrl] = ""

    @validator("SENTRY_DSN", pre=True)
    def sentry_dsn_can_be_blank(cls, v: str) -> Optional[str]:
        if len(v) == 0:
            return None
        return v

    SDS_SCAN_DB_HOST: str
    SDS_SCAN_DB_USER_NAME: str
    SDS_SCAN_DB_PASSWORD: str
    SDS_SCAN_DB_DATABASE: str
    SDS_SCAN_DB_DRIVER_NAME: Optional[str]
    SDS_SCAN_DB_PORT: Optional[str]
    SDS_SCAN_DB_SOCKET_DIR: Optional[str]
    SDS_SCAN_DB_CONNECTION_NAME: Optional[str]

    SQLALCHEMY_DATABASE_URI: Optional[PostgresDsn] = None

    @validator("SQLALCHEMY_DATABASE_URI", pre=True)
    def assemble_db_connection(cls, v: Optional[str], values: Dict[str, Any],) -> Any:
        if isinstance(v, str):
            return v
        if (
            os.getenv("ENV", "development") == "development"
            or os.getenv("ENV", "development") == "test"
        ):
            return PostgresDsn.build(
                scheme="postgresql",
                user=values.get("SDS_SCAN_DB_USER_NAME"),
                password=values.get("SDS_SCAN_DB_PASSWORD"),
                host=values.get("SDS_SCAN_DB_HOST"),
                path=f"/{values.get('SDS_SCAN_DB_DATABASE') or ''}",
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
                user=values.get("SDS_SCAN_DB_USER_NAME"),
                password=values.get("SDS_SCAN_DB_PASSWORD"),
                host=values.get("SDS_SCAN_DB_HOST"),
                path=f"/{values.get('SDS_SCAN_DB_DATABASE') or ''}",
            )

    SMTP_TLS: bool = True
    SMTP_PORT: Optional[int] = None
    SMTP_HOST: Optional[str] = None
    SMTP_USER: Optional[str] = None
    SMTP_PASSWORD: Optional[str] = None
    EMAILS_FROM_EMAIL: Optional[EmailStr] = None
    EMAILS_FROM_NAME: Optional[str] = None

    @validator("EMAILS_FROM_NAME")
    def get_project_name(cls, v: Optional[str], values: Dict[str, Any]) -> str:
        if not v:
            return values["PROJECT_NAME"]
        return v

    EMAIL_RESET_TOKEN_EXPIRE_HOURS: int = 48
    EMAIL_TEMPLATES_DIR: str = "/app/app/email-templates/build"
    EMAILS_ENABLED: bool = False

    @validator("EMAILS_ENABLED", pre=True)
    def get_emails_enabled(cls, v: bool, values: Dict[str, Any]) -> bool:
        return bool(
            values.get("SMTP_HOST")
            and values.get("SMTP_PORT")
            and values.get("EMAILS_FROM_EMAIL")
        )

    EMAIL_TEST_USER: EmailStr = "test@example.com"  # type: ignore
    FIRST_SUPERUSER: EmailStr
    FIRST_SUPERUSER_PASSWORD: str
    FIRST_SUPERUSER_COMPANY_UUID: str
    USERS_OPEN_REGISTRATION: bool = False

    SDS_SCAN_API: str
    SDS_GOLANG_API: str

    SLACK_WEBHOOK_URL_SDS: str
    SLACK_WEBHOOK_URL_REGISTRATION: str
    SLACK_WEBHOOK_URL_PLAN: str
    SLACK_WEBHOOK_URL_LOG: str
    SLACK_WEBHOOK_URL_INQUIRY: str
    SLACK_WEBHOOK_URL_GENERAL_CHANNEL: str
    SLACK_WEBHOOK_URL_DYNAMIC_LIST: str

    STRIPE_SECRET_KEY: str
    STRIPE_SUBSCRIPTION_ITERATION: int
    STRIPE_PRICE_FREE: str
    STRIPE_PRICE_STARTER: str
    STRIPE_PRICE_GROWTH: str
    STRIPE_PRICE_BUSINESS: str
    STRIPE_PRICE_ENTERPRISE: str
    STRIPE_WEBHOOK_SECRET_KEY: str
    STRIPE_CUSTOMER_PORTAL_CONFIG: str

    AWS_SES_REGION: str
    AWS_SES_ACCESS_KEY: str
    AWS_SES_SECRET_KEY: str

    GOOGLE_APPLICATION_CREDENTIALS: str
    GOOGLE_STORAGE_BUCKET: str

    QUOTATION_STARTER: str
    QUOTATION_BUSINESS: str
    QUOTATION_GROWTH: str
    QUOTATION_ENTERPRISE: str

    BOT_USER_UUID: str

    class Config:
        case_sensitive = True


settings = Settings()
