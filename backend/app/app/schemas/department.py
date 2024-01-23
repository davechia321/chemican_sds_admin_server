from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


class DepartmentBase(BaseSchema):
    uuid: str
    company_id: str
    name: str


class DepartmentCreate(DepartmentBase):
    uuid: Optional[str] = None
    company_id: str
    name: str


class DepartmentUpdate(DepartmentBase):
    uuid: str
    company_id: Optional[str] = None
    name: str


class DepartmentResponse(DepartmentBase):
    uuid: str
    company_id: str
    name: str
    created_at: datetime
    updated_at: datetime
