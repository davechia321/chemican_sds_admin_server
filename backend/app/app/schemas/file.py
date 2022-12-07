from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel

from app.schemas.sds import SdsBase, SdsCreate, SdsUpdate


# Shared properties
class FileBase(BaseModel):
    uuid: str
    name: str
    timestamp: int
    company_id: str
    user_id: str
    country: Optional[str] = None
    status_id: int
    sds: Optional[SdsBase] = None
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    deleted_at: Optional[datetime] = None
    note: str


# Properties to receive via API on creation
class FileCreate(FileBase):
    uuid: str
    name: str
    timestamp: int
    company_id: str
    user_id: str
    country: Optional[str] = None
    status_id: int
    sds: Optional[SdsCreate] = None
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    deleted_at: Optional[datetime] = None
    note: str


# Properties to receive via API on update
class FileUpdate(FileBase):
    uuid: str
    name: str
    timestamp: int
    company_id: str
    user_id: str
    country: Optional[str] = None
    status_id: int
    sds: Optional[SdsUpdate] = None
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    deleted_at: Optional[datetime] = None
    note: str


class FileInDBBase(FileBase):
    uuid: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class File(FileInDBBase):
    pass


# Additional properties stored in DB
class FileInDB(FileInDBBase):
    hashed_password: str
