from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


# Shared properties
class SdsSection1ManufacturerBase(BaseSchema):
    name: str
    address: str
    department: str
    phone: str
    email: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection1ManufacturerResponse(SdsSection1ManufacturerBase):
    id: int
    sds_id: str
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection1ManufacturerCreate(SdsSection1ManufacturerBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    deleted_at: Optional[datetime] = None
    pass


# Properties to receive via API on update
class SdsSection1ManufacturerUpdate(SdsSection1ManufacturerBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    deleted_at: Optional[datetime] = None
    pass


# Shared properties
class SdsSection1ImporterBase(BaseSchema):
    name: str
    address: str
    department: str
    phone: str
    email: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection1ImporterResponse(BaseSchema):
    id: int
    sds_id: str
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection1ImporterCreate(SdsSection1ImporterBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    deleted_at: Optional[datetime] = None
    pass


# Properties to receive via API on update
class SdsSection1ImporterUpdate(SdsSection1ImporterBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    deleted_at: Optional[datetime] = None
    pass

# Properties to receive via API on creation
