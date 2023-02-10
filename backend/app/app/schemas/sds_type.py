from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class SdsTypeBase(BaseModel):
    sds_id: str
    language_id: int
    is_embedded: bool
    fee: int
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsTypeCreate(SdsTypeBase):
    sds_id: str
    language_id: int
    is_embedded: bool
    fee: int
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsTypeUpdate(SdsTypeBase):
    sds_id: str
    language_id: int
    is_embedded: bool
    fee: int
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsTypeDelete(SdsTypeBase):
    sds_id: Optional[str]
    language_id: Optional[int]
    is_embedded: Optional[bool]
    fee: Optional[int]
    deleted_at: datetime
