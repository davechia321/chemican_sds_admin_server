from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


# Shared properties
class SdsSection9BoilingPointBase(BaseSchema):
    boiling_point: str
    boiling_point_unit: str
    boiling_point_min: Optional[float]
    boiling_point_max: Optional[float]
    boiling_point_inequality_sign: int
    measurement_method: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection9BoilingPointResponse(SdsSection9BoilingPointBase):
    id: int
    sds_id: str
    sds_product_id: int
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection9BoilingPointCreate(SdsSection9BoilingPointBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    pass


# Properties to receive via API on update
class SdsSection9BoilingPointUpdate(SdsSection9BoilingPointBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    pass


# Shared properties
class SdsSection9FlashPointBase(BaseSchema):
    flash_point: str
    flash_point_unit: str
    flash_point_min: Optional[float]
    flash_point_max: Optional[float]
    flash_point_inequality_sign: int
    measurement_method: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection9FlashPointResponse(SdsSection9FlashPointBase):
    id: int
    sds_id: str
    sds_product_id: int
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection9FlashPointCreate(SdsSection9FlashPointBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    pass


# Properties to receive via API on update
class SdsSection9FlashPointUpdate(SdsSection9FlashPointBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    pass


# Shared properties
class SdsSection9Base(BaseSchema):
    condition: str
    flash_point: str
    physical_condition: str
    form: str
    measurement_method: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection9Response(SdsSection9Base):
    id: int
    sds_id: str
    sds_product_id: int
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection9Create(SdsSection9Base):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    pass


# Properties to receive via API on update
class SdsSection9Update(SdsSection9Base):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    pass
