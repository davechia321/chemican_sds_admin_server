from datetime import date, datetime
from typing import Optional, List

from pydantic import BaseModel, Json

from app.schemas.sds_product import SdsProductBase, SdsProductCreate, SdsProductUpdate
from app.schemas.sds_section2_label import (
    SdsSection2LabelBase,
    SdsSection2LabelCreate,
    SdsSection2LabelUpdate,
)

# Shared properties
class SdsBase(BaseModel):
    uuid: str
    name: str
    timestamp: int
    company_id: str
    data: Optional[Json] = None
    company_name: str = ""
    updated_by: str
    note: str
    status_id: int
    sds_products: List[SdsProductBase]
    sds_section2_label: Optional[SdsSection2LabelBase]
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsCreate(SdsBase):
    name: str
    timestamp: int
    company_id: str
    data: Optional[Json] = None
    company_name: str = ""
    updated_by: str
    note: str
    status_id: int
    sds_section2_label: Optional[SdsSection2LabelCreate]
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsUpdate(SdsBase):
    name: str
    timestamp: int
    company_id: str
    data: Optional[Json] = None
    company_name: str = ""
    updated_by: str
    note: str
    status_id: int
    sds_section2_label: Optional[SdsSection2LabelUpdate]
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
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
