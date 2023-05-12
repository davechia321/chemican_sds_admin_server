from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel


# Shared properties
class SdsSection8Base(BaseModel):
    sds_id: Optional[str]
    skin_protection: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8Create(SdsSection8Base):
    sds_id: Optional[str]
    skin_protection: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8Update(SdsSection8Base):
    sds_id: Optional[str] = None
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
    sds_id: Optional[str]
    sds_section8_acgih_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8ACGIHCasUpdate(SdsSection8ACGIHCasBase):
    sds_id: Optional[str] = None
    sds_section8_acgih_material_id: Optional[int] = None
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
    sds_id: Optional[str]
    sds_section8_acgih_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection8ACGIHCasCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8ACGIHMaterialUpdate(SdsSection8ACGIHMaterialBase):
    sds_id: Optional[str] = None
    sds_section8_acgih_id: Optional[int] = None
    material_name: str
    cas_list: List[SdsSection8ACGIHCasUpdate]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8ACGIHBase(BaseModel):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category: str
    ppm: str
    amount: str
    other: str
    material_list: List[SdsSection8ACGIHMaterialBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8ACGIHCreate(SdsSection8ACGIHBase):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category: str
    ppm: str
    amount: str
    other: str
    material_list: List[SdsSection8ACGIHMaterialCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8ACGIHUpdate(SdsSection8ACGIHBase):
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category: str
    ppm: str
    amount: str
    other: str
    material_list: List[SdsSection8ACGIHMaterialUpdate]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8JSOHCasBase(BaseModel):
    sds_id: Optional[str]
    sds_section8_jsoh_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8JSOHCasCreate(SdsSection8JSOHCasBase):
    sds_id: Optional[str]
    sds_section8_jsoh_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8JSOHCasUpdate(SdsSection8JSOHCasBase):
    sds_id: Optional[str] = None
    sds_section8_jsoh_material_id: Optional[int] = None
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
    sds_id: Optional[str]
    sds_section8_jsoh_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection8JSOHCasCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8JSOHMaterialUpdate(SdsSection8JSOHMaterialBase):
    sds_id: Optional[str] = None
    sds_section8_jsoh_id: Optional[int] = None
    material_name: str
    cas_list: List[SdsSection8JSOHCasUpdate]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8JSOHBase(BaseModel):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category_concentration: str
    category_dust: str
    category_dust_respirable: str
    ppm: str
    amount: str
    other: str
    material_list: List[SdsSection8JSOHMaterialBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8JSOHCreate(SdsSection8JSOHBase):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category_concentration: str
    category_dust: str
    category_dust_respirable: str
    ppm: str
    amount: str
    other: str
    material_list: List[SdsSection8JSOHMaterialCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8JSOHUpdate(SdsSection8JSOHBase):
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category_concentration: str
    category_dust: str
    category_dust_respirable: str
    ppm: str
    amount: str
    other: str
    material_list: List[SdsSection8JSOHMaterialUpdate]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8DNELDMELCasBase(BaseModel):
    sds_id: Optional[str]
    sds_section8_dnel_dmel_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8DNELDMELCasCreate(SdsSection8DNELDMELCasBase):
    sds_id: Optional[str]
    sds_section8_dnel_dmel_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8DNELDMELCasUpdate(SdsSection8DNELDMELCasBase):
    sds_id: Optional[str] = None
    sds_section8_dnel_dmel_material_id: Optional[int] = None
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
    sds_id: Optional[str]
    sds_section8_dnel_dmel_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection8DNELDMELCasCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8DNELDMELMaterialUpdate(SdsSection8DNELDMELMaterialBase):
    sds_id: Optional[str] = None
    sds_section8_dnel_dmel_id: Optional[int] = None
    material_name: str
    cas_list: List[SdsSection8DNELDMELCasUpdate]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8DNELDMELBase(BaseModel):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category_user: str
    category_term: str
    category_dust_route: str
    category_measurement: str
    ppm: str
    amount: str
    other: str
    material_list: List[SdsSection8DNELDMELMaterialBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8DNELDMELCreate(SdsSection8DNELDMELBase):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category_user: str
    category_term: str
    category_dust_route: str
    category_measurement: str
    ppm: str
    amount: str
    other: str
    material_list: List[SdsSection8DNELDMELMaterialCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8DNELDMELUpdate(SdsSection8DNELDMELBase):
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category_user: str
    category_term: str
    category_dust_route: str
    category_measurement: str
    ppm: str
    amount: str
    other: str
    material_list: List[SdsSection8DNELDMELMaterialUpdate]
    deleted_at: Optional[datetime] = None
