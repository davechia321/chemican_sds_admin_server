from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel


# Shared properties
class SdsSection2HazardBase(BaseModel):
    id: int
    sds_id: str
    sds_section2_id: int
    hazard_id: int
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2HazardCreate(SdsSection2HazardBase):
    id: int
    sds_id: str
    sds_section2_id: int
    hazard_id: int
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection2HazardUpdate(SdsSection2HazardBase):
    id: int
    sds_id: str
    sds_section2_id: int
    hazard_id: int
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2HazardDelete(SdsSection2HazardBase):
    id: int
    sds_id: str
    sds_section2_id: int
    hazard_id: int
    deleted_at: Optional[datetime] = None


class SdsSection2HazardInDBBase(SdsSection2HazardBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsSection2Hazard(SdsSection2HazardInDBBase):
    pass


# Additional properties stored in DB
class SdsSection2HazardInDB(SdsSection2HazardInDBBase):
    hashed_password: str


# Shared properties
class SdsSection2Base(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    item_id: int
    category_id: int
    sds_section2_hazard_list: List[SdsSection2HazardBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2Create(SdsSection2Base):
    id: int
    sds_id: str
    sds_product_id: int
    item_id: int
    category_id: int
    sds_section2_hazard_list: List[SdsSection2HazardCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection2Update(SdsSection2Base):
    id: int
    sds_id: str
    sds_product_id: int
    item_id: int
    category_id: int
    sds_section2_hazard_list: List[SdsSection2HazardUpdate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2Delete(SdsSection2Base):
    id: int
    sds_id: str
    sds_product_id: int
    item_id: int
    category_id: int
    sds_section2_hazard_list: List[SdsSection2HazardDelete]
    deleted_at: Optional[datetime] = None


class SdsSection2InDBBase(SdsSection2Base):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsSection2(SdsSection2InDBBase):
    pass


# Additional properties stored in DB
class SdsSection2InDB(SdsSection2InDBBase):
    hashed_password: str

