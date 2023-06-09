from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class SdsSection9Base(BaseModel):
    sds_id: str
    sds_product_id: int
    condition: str
    flash_point: str
    physical_condition: str
    form: str
    measurement_method: str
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
