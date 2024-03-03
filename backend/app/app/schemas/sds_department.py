from typing import Optional

from app.schemas.base import BaseSchema


class SdsDepartmentBase(BaseSchema):
    id: int
    department_id: str
    sds_id: str


class SdsDepartmentCreate(SdsDepartmentBase):
    id: Optional[int] = None

