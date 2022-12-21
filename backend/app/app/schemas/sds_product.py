from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel

from app.schemas.sds_section3 import (
    SdsSection3Base,
    SdsSection3Create,
    SdsSection3Update,
)

# Shared properties
class SdsProductBase(BaseModel):
    name: str
    sds_id: str
    sds_section3_list: List[SdsSection3Base]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsProductCreate(SdsProductBase):
    name: str
    sds_id: str
    sds_section3_list: List[SdsSection3Create]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsProductUpdate(SdsProductBase):
    name: str
    sds_id: str
    sds_section3_list: List[SdsSection3Update]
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
