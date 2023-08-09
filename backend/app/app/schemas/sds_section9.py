from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class SdsSection9BoilingPointBase(BaseModel):
    id: Optional[int] = None
    sds_id: str
    sds_section9_id: int
    boiling_point: str
    boiling_point_unit: str
    boiling_point_min: Optional[float]
    boiling_point_max: Optional[float]
    boiling_point_inequarity_sign_min: str
    boiling_point_inequarity_sign_max: str
    measurement_method: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection9BoilingPointCreate(SdsSection9BoilingPointBase):
    pass


# Properties to receive via API on update
class SdsSection9BoilingPointUpdate(SdsSection9BoilingPointBase):
    pass


# Properties to receive via API on creation
class SdsSection9BoilingPointDelete(SdsSection9BoilingPointBase):
    pass


# Shared properties
class SdsSection9FlashPointBase(BaseModel):
    id: Optional[int] = None
    sds_id: str
    sds_section9_id: int
    flash_point: str
    flash_point_unit: str
    flash_point_min: Optional[float]
    flash_point_max: Optional[float]
    flash_point_inequarity_sign_min: str
    flash_point_inequarity_sign_max: str
    measurement_method: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection9FlashPointCreate(SdsSection9FlashPointBase):
    pass


# Properties to receive via API on update
class SdsSection9FlashPointUpdate(SdsSection9FlashPointBase):
    pass


# Properties to receive via API on creation
class SdsSection9FlashPointDelete(SdsSection9FlashPointBase):
    pass


# Shared properties
class SdsSection9Base(BaseModel):
    sds_id: str
    sds_product_id: int
    condition: str
    flash_point: str
    physical_condition: str
    form: str
    measurement_method: str
    flash_point_list: list[SdsSection9FlashPointBase] = []
    boiling_point_list: list[SdsSection9BoilingPointBase] = []
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection9Create(SdsSection9Base):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: int
    condition: str
    flash_point: str
    physical_condition: str
    form: str
    measurement_method: str
    flash_point_list: list[SdsSection9FlashPointCreate] = []
    boiling_point_list: list[SdsSection9BoilingPointCreate] = []
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection9Update(SdsSection9Base):
    id: Optional[int]
    sds_id: str
    sds_product_id: int
    condition: str
    flash_point: str
    physical_condition: str
    form: str
    measurement_method: str
    flash_point_list: list[SdsSection9FlashPointUpdate] = []
    boiling_point_list: list[SdsSection9BoilingPointCreate] = []
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection9Delete(SdsSection9Base):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: int
    condition: str
    flash_point: str
    physical_condition: str
    form: str
    measurement_method: str
    flash_point_list: list[SdsSection9FlashPointDelete] = []
    boiling_point_list: list[SdsSection9BoilingPointDelete] = []
    deleted_at: Optional[datetime] = None


class SdsSection9InDBBase(SdsSection9Base):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsSection9(SdsSection9InDBBase):
    pass


# Additional properties stored in DB
class SdsSection9InDB(SdsSection9InDBBase):
    hashed_password: str
