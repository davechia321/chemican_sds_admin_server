from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


# Shared properties
class SdsSection14Base(BaseSchema):
    un_number: Optional[str] = "" # This field is optional and can be an empty string
    un_number_list: list[str]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection14Response(SdsSection14Base):
    id: int
    sds_id: str
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection14Create(SdsSection14Base):
    id: Optional[int] = None
    sds_id: str
    pass


# Properties to receive via API on update
class SdsSection14Update(SdsSection14Base):
    id: Optional[int] = None
    sds_id: str
    pass
