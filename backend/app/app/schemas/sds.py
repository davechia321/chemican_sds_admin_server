from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Json


# Shared properties
class SdsBase(BaseModel):
    uuid: str
    company_id: str
    file_id: str
    data: Optional[Json] = None
    whole_text: str = ""
    company_name: str = ""
    product_name: str = ""
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsCreate(SdsBase):
    uuid: str
    company_id: str
    file_id: str
    data: Optional[Json] = None
    whole_text: str = ""
    company_name: str = ""
    product_name: str = ""
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsUpdate(SdsBase):
    uuid: str
    company_id: str
    file_id: str
    data: Optional[Json] = None
    whole_text: str = ""
    company_name: str = ""
    product_name: str = ""
    deleted_at: Optional[datetime] = None


class SdsInDBBase(SdsBase):
    uuid: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class Sds(SdsInDBBase):
    pass


# Additional properties stored in DB
class SdsInDB(SdsInDBBase):
    hashed_password: str
