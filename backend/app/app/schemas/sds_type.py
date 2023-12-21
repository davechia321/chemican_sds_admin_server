from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


# Shared properties
class SdsTypeBase(BaseSchema):
    language_id: int
    is_embedded: bool
    fee: int
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsTypeResponse(SdsTypeBase):
    id: int
    sds_id: str
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsTypeCreate(SdsTypeBase):
    id: Optional[int] = None
    sds_id: str
    pass


# Properties to receive via API on update
class SdsTypeUpdate(SdsTypeBase):
    id: Optional[int] = None
    sds_id: str
    pass
