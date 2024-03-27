from datetime import datetime
from typing import List
from pydantic import Field

from app.schemas.base import BaseSchema
from app.schemas.permission import PermissionResponse


class RoleBase(BaseSchema):
    id: int
    name: str
    permissions: List[PermissionResponse]
    created_at: datetime
    updated_at: datetime


class RoleResponse(RoleBase):
    created_at: datetime = Field(exclude=True)
    updated_at: datetime = Field(exclude=True)
