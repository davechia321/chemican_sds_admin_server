from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class SdsSection14Base(BaseModel):
    sds_id: str
    un_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection14Create(SdsSection14Base):
    sds_id: str
    un_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection14Update(SdsSection14Base):
    id: Optional[int]
    sds_id: str
    un_number: str
    deleted_at: Optional[datetime] = None


class SdsSection14InDBBase(SdsSection14Base):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsSection14(SdsSection14InDBBase):
    pass


# Additional properties stored in DB
class SdsSection14InDB(SdsSection14InDBBase):
    hashed_password: str
