from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class SdsSection1ManufacturerBase(BaseModel):
    sds_id: str
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection1ManufacturerCreate(SdsSection1ManufacturerBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection1ManufacturerUpdate(SdsSection1ManufacturerBase):
    id: Optional[int]
    sds_id: str
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection1ManufacturerDelete(SdsSection1ManufacturerBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    deleted_at: Optional[datetime] = None


class SdsSection1ManufacturerInDBBase(SdsSection1ManufacturerBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsSection1Manufacturer(SdsSection1ManufacturerInDBBase):
    pass


# Additional properties stored in DB
class SdsSection1ManufacturerInDB(SdsSection1ManufacturerInDBBase):
    hashed_password: str


# Shared properties
class SdsSection1ImporterBase(BaseModel):
    sds_id: str
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection1ImporterCreate(SdsSection1ImporterBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection1ImporterUpdate(SdsSection1ImporterBase):
    id: Optional[int]
    sds_id: str
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection1ImporterDelete(SdsSection1ImporterBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    deleted_at: Optional[datetime] = None


class SdsSection1ImporterInDBBase(SdsSection1ImporterBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsSection1Importer(SdsSection1ImporterInDBBase):
    pass


# Additional properties stored in DB
class SdsSection1ImporterInDB(SdsSection1ImporterInDBBase):
    hashed_password: str
