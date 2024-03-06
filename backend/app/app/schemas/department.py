from datetime import datetime

from pydantic import Field
from typing import Optional

from app.schemas.base import BaseSchema


class DepartmentBase(BaseSchema):
    uuid: str
    company_id: str
    name: str
    deleted_at: Optional[datetime] = None


class DepartmentCreate(DepartmentBase):
    uuid: Optional[str] = None
    company_id: str
    name: str


class DepartmentUpdate(DepartmentBase):
    uuid: str
    company_id: str
    name: str


class DepartmentResponse(DepartmentBase):
    company_id: str = Field(exclude=True)
    deleted_at: Optional[datetime] = Field(exclude=True)
