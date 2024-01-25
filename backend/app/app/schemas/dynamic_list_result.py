from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema
from app.schemas.sds import SdsForUser


class DynamicListResultRequest(BaseSchema):
    dynamic_list_id: int
    company_id: str
    uuid: str
    cause: Optional[str] = None


# Shared properties
class DynamicListResult(BaseSchema):
    dynamic_list_id: int
    sds_id: str
    company_id: str
    sds_id: str
    dynamic_list_id: int
    user_id: Optional[str] = None
    source: Optional[int] = None
    cause: Optional[str] = None
    note: Optional[str] = None

# Properties to receive via API on creation


class DynamicListResultCreate(DynamicListResult):
    pass


# Properties to receive via API on update
class DynamicListResultUpdate(DynamicListResult):
    id: int
    deleted_at: Optional[datetime] = None


class DynamicListResultDelete(DynamicListResult):
    id: int
    deleted_at: datetime


class DynamicListResultResponse(DynamicListResult):
    id: int
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None
    sds: SdsForUser
