from typing import Optional

from app.schemas.base import BaseSchema


class DepartmentUserBase(BaseSchema):
    id: int
    department_id: str
    user_id: str


class DepartmentUserCreate(DepartmentUserBase):
    id: Optional[int] = None
    department_id: str
    user_id: str

