from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel


# Shared properties
class SdsSection3CasBase(BaseModel):
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection3CasCreate(SdsSection3CasBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section3_material_id: Optional[int] = None
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection3CasUpdate(SdsSection3CasBase):
    id: Optional[int]
    sds_id: Optional[str] = None
    sds_section3_material_id: Optional[int] = None
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection3CasDelete(SdsSection3CasBase):
    id: Optional[int] = None
    sds_id: Optional[int] = None
    sds_section3_material_id: Optional[int] = None
    cas_number: str
    deleted_at: Optional[datetime] = None


class SdsSection3CasInDBBase(SdsSection3CasBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsSection3Cas(SdsSection3CasBase):
    pass


# Additional properties stored in DB
class SdsSection3CasInDB(SdsSection3CasBase):
    hashed_password: str


# Shared properties
class SdsSection3MaterialBase(BaseModel):
    id: int
    sds_id: str
    sds_section3_id: int
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    concentration_inequarity_sign_min: str
    concentration_inequarity_sign_max: str
    concentration_unit: str
    concentration_min: Optional[float]
    concentration_max: Optional[float]
    sds_section3_cas_list: List[SdsSection3CasBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection3MaterialCreate(SdsSection3MaterialBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    concentration_inequarity_sign_min: str
    concentration_inequarity_sign_max: str
    concentration_unit: str
    concentration_min: Optional[float]
    concentration_max: Optional[float]
    sds_section3_cas_list: List[SdsSection3CasCreate]
    pass


# Properties to receive via API on update
class SdsSection3MaterialUpdate(SdsSection3MaterialBase):
    id: Optional[int]
    sds_id: str
    sds_product_id: Optional[int]
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    concentration_inequarity_sign_min: str
    concentration_inequarity_sign_max: str
    concentration_unit: str
    concentration_min: Optional[float]
    concentration_max: Optional[float]
    sds_section3_cas_list: List[SdsSection3CasUpdate]
    pass


# Properties to receive via API on creation
class SdsSection3MaterialDelete(SdsSection3MaterialBase):
    sds_section3_cas_list: List[SdsSection3CasDelete]
    pass


# Shared properties
class SdsSection3Base(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    material_list: List[SdsSection3MaterialBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection3Create(SdsSection3Base):
    composition: str
    material_list: List[SdsSection3MaterialCreate]


# Properties to receive via API on update
class SdsSection3Update(SdsSection3Base):
    composition: str
    material_list: List[SdsSection3MaterialUpdate]


# Properties to receive via API on creation
class SdsSection3Delete(SdsSection3Base):
    composition: str
    material_list: List[SdsSection3MaterialDelete]


class SdsSection3InDBBase(SdsSection3Base):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsSection3(SdsSection3InDBBase):
    pass


# Additional properties stored in DB
class SdsSection3InDB(SdsSection3InDBBase):
    hashed_password: str
