from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel


# Shared properties
class SdsSection8Base(BaseModel):
    sds_id: str
    skin_protection: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8Create(SdsSection8Base):
    id: int
    sds_id: str
    skin_protection: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8Update(SdsSection8Base):
    id: int
    sds_id: str
    skin_protection: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8Delete(SdsSection8Base):
    id: int
    sds_id: str
    skin_protection: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8ACGIHCasBase(BaseModel):
    sds_id: Optional[str]
    sds_section8_acgih_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8ACGIHCasCreate(SdsSection8ACGIHCasBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section8_acgih_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8ACGIHCasUpdate(SdsSection8ACGIHCasBase):
    id: Optional[int]
    sds_id: Optional[str] = None
    sds_section8_acgih_material_id: Optional[int] = None
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8ACGIHCasDelete(SdsSection8ACGIHCasBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section8_acgih_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8ACGIHMaterialBase(BaseModel):
    sds_id: Optional[str]
    sds_section8_acgih_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection8ACGIHCasBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8ACGIHMaterialCreate(SdsSection8ACGIHMaterialBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section8_acgih_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection8ACGIHCasCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8ACGIHMaterialUpdate(SdsSection8ACGIHMaterialBase):
    id: Optional[int]
    sds_id: Optional[str] = None
    sds_section8_acgih_id: Optional[int] = None
    material_name: str
    cas_list: List[SdsSection8ACGIHCasUpdate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8ACGIHMaterialDelete(SdsSection8ACGIHMaterialBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section8_acgih_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection8ACGIHCasDelete]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8ACGIHBase(BaseModel):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8ACGIHMaterialBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8ACGIHCreate(SdsSection8ACGIHBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8ACGIHMaterialCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8ACGIHUpdate(SdsSection8ACGIHBase):
    id: Optional[int]
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8ACGIHMaterialUpdate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8ACGIHDelete(SdsSection8ACGIHBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8ACGIHMaterialDelete]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8JSOHCasBase(BaseModel):
    sds_id: Optional[str]
    sds_section8_jsoh_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8JSOHCasCreate(SdsSection8JSOHCasBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section8_jsoh_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8JSOHCasUpdate(SdsSection8JSOHCasBase):
    id: Optional[int]
    sds_id: Optional[str] = None
    sds_section8_jsoh_material_id: Optional[int] = None
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8JSOHCasDelete(SdsSection8JSOHCasBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section8_jsoh_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8JSOHMaterialBase(BaseModel):
    sds_id: Optional[str]
    sds_section8_jsoh_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection8JSOHCasBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8JSOHMaterialCreate(SdsSection8JSOHMaterialBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section8_jsoh_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection8JSOHCasCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8JSOHMaterialUpdate(SdsSection8JSOHMaterialBase):
    id: Optional[int]
    sds_id: Optional[str] = None
    sds_section8_jsoh_id: Optional[int] = None
    material_name: str
    cas_list: List[SdsSection8JSOHCasUpdate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8JSOHMaterialDelete(SdsSection8JSOHMaterialBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section8_jsoh_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection8JSOHCasDelete]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8JSOHBase(BaseModel):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category_concentration_id: int
    category_dust_id: int
    category_dust_respirable_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8JSOHMaterialBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8JSOHCreate(SdsSection8JSOHBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category_concentration_id: int
    category_dust_id: int
    category_dust_respirable_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8JSOHMaterialCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8JSOHUpdate(SdsSection8JSOHBase):
    id: Optional[int]
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category_concentration_id: int
    category_dust_id: int
    category_dust_respirable_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8JSOHMaterialUpdate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8JSOHDelete(SdsSection8JSOHBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category_concentration_id: int
    category_dust_id: int
    category_dust_respirable_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8JSOHMaterialDelete]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8DNELDMELCasBase(BaseModel):
    sds_id: Optional[str]
    sds_section8_dnel_dmel_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8DNELDMELCasCreate(SdsSection8DNELDMELCasBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section8_dnel_dmel_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8DNELDMELCasUpdate(SdsSection8DNELDMELCasBase):
    id: Optional[int]
    sds_id: Optional[str] = None
    sds_section8_dnel_dmel_material_id: Optional[int] = None
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8DNELDMELCasDelete(SdsSection8DNELDMELCasBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section8_dnel_dmel_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8DNELDMELMaterialBase(BaseModel):
    sds_id: Optional[str]
    sds_section8_dnel_dmel_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection8DNELDMELCasBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8DNELDMELMaterialCreate(SdsSection8DNELDMELMaterialBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section8_dnel_dmel_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection8DNELDMELCasCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8DNELDMELMaterialUpdate(SdsSection8DNELDMELMaterialBase):
    id: Optional[int]
    sds_id: Optional[str] = None
    sds_section8_dnel_dmel_id: Optional[int] = None
    material_name: str
    cas_list: List[SdsSection8DNELDMELCasUpdate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8DNELDMELMaterialDelete(SdsSection8DNELDMELMaterialBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section8_dnel_dmel_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection8DNELDMELCasDelete]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8DNELDMELBase(BaseModel):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category_user_id: int
    category_term_id: int
    category_dust_route_id: int
    category_measurement_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8DNELDMELMaterialBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8DNELDMELCreate(SdsSection8DNELDMELBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category_user_id: int
    category_term_id: int
    category_dust_route_id: int
    category_measurement_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8DNELDMELMaterialCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8DNELDMELUpdate(SdsSection8DNELDMELBase):
    id: Optional[int]
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category_user_id: int
    category_term_id: int
    category_dust_route_id: int
    category_measurement_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8DNELDMELMaterialUpdate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8DNELDMELDelete(SdsSection8DNELDMELBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category_user_id: int
    category_term_id: int
    category_dust_route_id: int
    category_measurement_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsSection8DNELDMELMaterialDelete]
    deleted_at: Optional[datetime] = None
