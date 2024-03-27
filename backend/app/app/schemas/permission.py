from datetime import datetime
from pydantic import Field

from app.schemas.base import BaseSchema


class PermissionBase(BaseSchema):
    id: str
    name: str
    created_at: datetime
    updated_at: datetime


class PermissionResponse(PermissionBase):
    created_at: datetime = Field(exclude=True)
    updated_at: datetime = Field(exclude=True)
