from typing import Optional

from app.schemas.base import BaseSchema


class SdsDepartmentBase(BaseSchema):
    uuid: str
    department_id: str
    sds_id: str


class SdsDepartmentCreate(SdsDepartmentBase):
    uuid: Optional[str] = None

