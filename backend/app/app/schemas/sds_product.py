from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class SdsProductBase(BaseModel):
    name: str
    sds_id: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsProductCreate(SdsProductBase):
    name: str
    sds_id: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsProductUpdate(SdsProductBase):
    name: str
    sds_id: str
    deleted_at: Optional[datetime] = None


class SdsProductInDBBase(SdsProductBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsProduct(SdsProductInDBBase):
    pass


# Additional properties stored in DB
class SdsProductInDB(SdsProductInDBBase):
    hashed_password: str
