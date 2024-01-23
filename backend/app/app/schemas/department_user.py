from typing import Optional

from app.schemas.base import BaseSchema


class DepartmentUserBase(BaseSchema):
    uuid: str
    department_id: str
    user_id: str


class DepartmentUserCreate(DepartmentUserBase):
    uuid: Optional[str] = None
    department_id: str
    user_id: str

