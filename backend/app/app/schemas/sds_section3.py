from datetime import datetime
from typing import List, Optional

from app.schemas.base import BaseSchema


# Shared properties
class SdsSection3CasBase(BaseSchema):
    cas_number: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection3CasResponse(SdsSection3CasBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section3_material_id: Optional[int] = None
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection3CasCreate(SdsSection3CasBase):
    id: Optional[int] = None
    sds_id: str
    sds_section3_material_id: Optional[int] = None
    pass

# Properties to receive via API on update


class SdsSection3CasUpdate(SdsSection3CasBase):
    id: Optional[int] = None
    sds_id: str
    sds_section3_material_id: Optional[int] = None
    pass


# Shared properties
class SdsSection3MaterialBase(BaseSchema):
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    is_stated: bool
    concentration_inequality_sign: int
    concentration_unit: str
    concentration_min: Optional[float] = None
    concentration_max: Optional[float] = None
    is_impurity: bool = False
    cas_list: List[SdsSection3CasBase]
    parent_material_id: Optional[int] = None
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection3MaterialResponse(SdsSection3MaterialBase):
    id: int
    sds_id: str
    sds_section3_id: int
    cas_list: List[SdsSection3CasResponse]
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection3MaterialCreate(SdsSection3MaterialBase):
    id: Optional[int] = None
    sds_id: str
    sds_section3_id: Optional[int] = None
    temp_material_id: Optional[str] = None  # Frontend-generated UUID for new materials
    temp_parent_material_id: Optional[str] = None  # Reference to parent's temp_material_id
    cas_list: List[SdsSection3CasCreate]
    pass


# Properties to receive via API on update
class SdsSection3MaterialUpdate(SdsSection3MaterialBase):
    id: Optional[int] = None
    sds_id: str
    sds_section3_id: Optional[int] = None
    temp_material_id: Optional[str] = None  # Frontend-generated UUID for new materials
    temp_parent_material_id: Optional[str] = None  # Reference to parent's temp_material_id
    cas_list: List[SdsSection3CasUpdate]
    pass


# Shared properties
class SdsSection3Base(BaseSchema):
    composition_id: int
    material_list: List[SdsSection3MaterialBase]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection3Response(SdsSection3Base):
    id: int
    sds_id: str
    sds_product_id: int
    composition_id: int
    material_list: List[SdsSection3MaterialResponse]
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection3Create(SdsSection3Base):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    aliases: Optional[List[str]] = None
    synonyms: Optional[List[str]] = None
    chemical_properties: Optional[List[str]] = None
    material_list: List[SdsSection3MaterialCreate]
    pass


# Properties to receive via API on update
class SdsSection3Update(SdsSection3Base):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    aliases: List[str]
    synonyms: List[str]
    chemical_properties: List[str]
    material_list: List[SdsSection3MaterialUpdate]
    pass