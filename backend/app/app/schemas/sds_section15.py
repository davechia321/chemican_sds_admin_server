from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel


# Shared properties
class SdsSection15CasBase(BaseModel):
    sds_id: Optional[str]
    sds_section15_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection15CasCreate(SdsSection15CasBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section15_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection15CasUpdate(SdsSection15CasBase):
    id: Optional[int]
    sds_id: Optional[str]
    sds_section15_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection15CasDelete(SdsSection15CasBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section15_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection15MaterialBase(BaseModel):
    sds_id: Optional[str]
    sds_section15_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection15CasBase]
    deleted_at: Optional[datetime] = None


class SdsSection15MaterialCreate(SdsSection15MaterialBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section15_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection15CasCreate]
    deleted_at: Optional[datetime] = None


class SdsSection15MaterialUpdate(SdsSection15MaterialBase):
    id: Optional[int]
    sds_id: Optional[str]
    sds_section15_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection15CasUpdate]
    deleted_at: Optional[datetime] = None


class SdsSection15MaterialDelete(SdsSection15MaterialBase):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_section15_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection15CasDelete]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection15Base(BaseModel):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    law_id: int
    regulation1_id: int
    regulation2_id: int
    regulation3_id: int
    regulation4_id: int
    regulation5_id: int
    applicable: bool
    material_list: List[SdsSection15MaterialBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection15Create(SdsSection15Base):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_product_id: Optional[int]
    law_id: int
    regulation1_id: int
    regulation2_id: int
    regulation3_id: int
    regulation4_id: int
    regulation5_id: int
    applicable: bool
    material_list: List[SdsSection15MaterialCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection15Update(SdsSection15Base):
    id: Optional[int]
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    law_id: int
    regulation1_id: int
    regulation2_id: int
    regulation3_id: int
    regulation4_id: int
    regulation5_id: int
    applicable: bool
    material_list: List[SdsSection15MaterialUpdate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection15Delete(SdsSection15Base):
    id: Optional[int] = None
    sds_id: Optional[str] = None
    sds_product_id: Optional[int]
    law_id: int
    regulation1_id: int
    regulation2_id: int
    regulation3_id: int
    regulation4_id: int
    regulation5_id: int
    applicable: bool
    material_list: List[SdsSection15MaterialDelete]
    deleted_at: Optional[datetime] = None
