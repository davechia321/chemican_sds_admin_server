from datetime import datetime
from typing import List, Optional

from app.schemas.base import BaseSchema

# Shared properties


class SdsSection8Base(BaseSchema):
    skin_protection: str
    protective_equipment_of_skin: str
    deleted_at: Optional[datetime] = None


class SdsSection8Response(SdsSection8Base):
    id: int
    sds_id: str
    skin_protection: str
    protective_equipment_of_skin: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8Create(SdsSection8Base):
    sds_id: str
    pass


# Properties to receive via API on update
class SdsSection8Update(SdsSection8Base):
    id: Optional[int] = None
    sds_id: str
    pass


# Shared properties
class SdsSection8ACGIHCasBase(BaseSchema):
    cas_number: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8ACGIHCasResponse(SdsSection8ACGIHCasBase):
    id: int
    sds_id: str
    sds_section8_acgih_material_id: int
    cas_number: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8ACGIHCasCreate(SdsSection8ACGIHCasBase):
    id: Optional[int] = None
    sds_id: str
    sds_section8_acgih_material_id: Optional[int] = None
    pass


# Properties to receive via API on update
class SdsSection8ACGIHCasUpdate(SdsSection8ACGIHCasBase):
    id: Optional[int] = None
    sds_id: str
    sds_section8_acgih_material_id: Optional[int] = None
    pass


# Shared properties
class SdsSection8ACGIHMaterialBase(BaseSchema):
    material_name: str
    cas_list: List[SdsSection8ACGIHCasBase]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8ACGIHMaterialResponse(SdsSection8ACGIHMaterialBase):
    id: int
    sds_id: str
    sds_section8_acgih_id: int
    material_name: str
    cas_list: List[SdsSection8ACGIHCasResponse]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8ACGIHMaterialCreate(SdsSection8ACGIHMaterialBase):
    id: Optional[int] = None
    sds_id: str
    sds_section8_acgih_id: Optional[int] = None
    cas_list: List[SdsSection8ACGIHCasCreate]
    pass


# Properties to receive via API on update
class SdsSection8ACGIHMaterialUpdate(SdsSection8ACGIHMaterialBase):
    id: Optional[int] = None
    sds_id: str
    sds_section8_acgih_id: Optional[int] = None
    cas_list: List[SdsSection8ACGIHCasUpdate]
    pass


# Shared properties
class SdsSection8ACGIHBase(BaseSchema):
    category_id: int
    concentration: Optional[float] = None
    concentration_note: str
    concentration_unit: str
    amount: Optional[float] = None
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8ACGIHMaterialBase]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8ACGIHResponse(SdsSection8ACGIHBase):
    id: int
    sds_id: str
    sds_product_id: int
    material_list: List[SdsSection8ACGIHMaterialResponse]
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection8ACGIHCreate(SdsSection8ACGIHBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    material_list: List[SdsSection8ACGIHMaterialCreate]
    pass


# Properties to receive via API on update
class SdsSection8ACGIHUpdate(SdsSection8ACGIHBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    material_list: List[SdsSection8ACGIHMaterialUpdate]
    pass


# Shared properties
class SdsSection8JSOHCasBase(BaseSchema):
    cas_number: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8JSOHCasResponse(SdsSection8JSOHCasBase):
    id: int
    sds_id: str
    sds_section8_jsoh_material_id: int
    created_at: datetime
    updated_at: datetime

# Properties to receive via API on creation


class SdsSection8JSOHCasCreate(SdsSection8JSOHCasBase):
    id: Optional[int] = None
    sds_id: str
    sds_section8_jsoh_material_id: Optional[int] = None
    pass


# Properties to receive via API on update
class SdsSection8JSOHCasUpdate(SdsSection8JSOHCasBase):
    id: Optional[int] = None
    sds_id: str
    sds_section8_jsoh_material_id: Optional[int] = None
    pass


# Shared properties
class SdsSection8JSOHMaterialBase(BaseSchema):
    material_name: str
    cas_list: List[SdsSection8JSOHCasBase]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8JSOHMaterialResponse(SdsSection8JSOHMaterialBase):
    id: int
    sds_id: str
    sds_section8_jsoh_id: int
    cas_list: List[SdsSection8JSOHCasResponse]
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection8JSOHMaterialCreate(SdsSection8JSOHMaterialBase):
    id: Optional[int] = None
    sds_id: str
    sds_section8_jsoh_id: Optional[int] = None
    cas_list: List[SdsSection8JSOHCasCreate]
    pass


# Properties to receive via API on update
class SdsSection8JSOHMaterialUpdate(SdsSection8JSOHMaterialBase):
    id: Optional[int] = None
    sds_id: str
    sds_section8_jsoh_id: Optional[int] = None
    cas_list: List[SdsSection8JSOHCasUpdate]
    pass


# Shared properties
class SdsSection8JSOHBase(BaseSchema):
    category_concentration_id: int
    category_dust_id: int
    category_dust_respirable_id: int
    concentration: Optional[float] = None
    concentration_note: str
    concentration_unit: str
    amount: Optional[float] = None
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8JSOHMaterialBase]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8JSOHResponse(SdsSection8JSOHBase):
    id: int
    sds_id: str
    sds_product_id: int
    material_list: List[SdsSection8JSOHMaterialResponse]
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection8JSOHCreate(SdsSection8JSOHBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    material_list: List[SdsSection8JSOHMaterialCreate]
    pass


# Properties to receive via API on update
class SdsSection8JSOHUpdate(SdsSection8JSOHBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    material_list: List[SdsSection8JSOHMaterialUpdate]
    pass


# Shared properties
class SdsSection8DNELDMELCasBase(BaseSchema):
    cas_number: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8DNELDMELCasResponse(SdsSection8DNELDMELCasBase):
    id: int
    sds_id: str
    sds_section8_dnel_dmel_material_id: int
    cas_number: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8DNELDMELCasCreate(SdsSection8DNELDMELCasBase):
    id: Optional[int] = None
    sds_id: str
    sds_section8_dnel_dmel_material_id: Optional[int] = None
    pass


# Properties to receive via API on update
class SdsSection8DNELDMELCasUpdate(SdsSection8DNELDMELCasBase):
    id: Optional[int] = None
    sds_id: str
    sds_section8_dnel_dmel_material_id: Optional[int] = None
    pass


# Shared properties
class SdsSection8DNELDMELMaterialBase(BaseSchema):
    material_name: str
    cas_list: List[SdsSection8DNELDMELCasBase]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8DNELDMELMaterialResponse(SdsSection8DNELDMELMaterialBase):
    id: int
    sds_id: str
    sds_section8_dnel_dmel_id: int
    cas_list: List[SdsSection8DNELDMELCasResponse]
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection8DNELDMELMaterialCreate(SdsSection8DNELDMELMaterialBase):
    id: Optional[int] = None
    sds_id: str
    sds_section8_dnel_dmel_id: Optional[int] = None
    cas_list: List[SdsSection8DNELDMELCasCreate]
    pass


# Properties to receive via API on update
class SdsSection8DNELDMELMaterialUpdate(SdsSection8DNELDMELMaterialBase):
    id: Optional[int] = None
    sds_id: str
    sds_section8_dnel_dmel_id: Optional[int] = None
    cas_list: List[SdsSection8DNELDMELCasUpdate]
    pass


# Shared properties
class SdsSection8DNELDMELBase(BaseSchema):
    category_user_id: int
    category_term_id: int
    category_dust_route_id: int
    category_measurement_id: int
    concentration: Optional[float] = None
    concentration_note: str
    concentration_unit: str
    amount: Optional[float] = None
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8DNELDMELMaterialBase]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8DNELDMELResponse(SdsSection8DNELDMELBase):
    id: int
    sds_id: str
    sds_product_id: int
    material_list: List[SdsSection8DNELDMELMaterialResponse]
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection8DNELDMELCreate(SdsSection8DNELDMELBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    material_list: List[SdsSection8DNELDMELMaterialCreate]
    pass


# Properties to receive via API on update
class SdsSection8DNELDMELUpdate(SdsSection8DNELDMELBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    material_list: List[SdsSection8DNELDMELMaterialUpdate]
    pass
