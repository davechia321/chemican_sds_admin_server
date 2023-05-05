from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel


# Shared properties
class SdsSection15CasBase(BaseModel):
    sds_id: Optional[str]
    sds_section15_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection15CasCreate(SdsSection15CasBase):
    sds_id: Optional[str]
    sds_section15_material_id: Optional[int]
    cas_number: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection15CasUpdate(SdsSection15CasBase):
    sds_id: Optional[str]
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
    sds_id: Optional[str]
    sds_section15_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection15CasCreate]
    deleted_at: Optional[datetime] = None
    pass


class SdsSection15MaterialUpdate(SdsSection15MaterialBase):
    sds_id: Optional[str]
    sds_section15_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection15CasUpdate]
    deleted_at: Optional[datetime] = None
    pass


# Shared properties
class SdsSection15Base(BaseModel):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    law: str
    regulation1: str
    regulation2: str
    regulation3: str
    regulation4: str
    regulation5: str
    applicable: bool
    material_list: List[SdsSection15MaterialBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection15Create(SdsSection15Base):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    law: str
    regulation1: str
    regulation2: str
    regulation3: str
    regulation4: str
    regulation5: str
    applicable: bool
    material_list: List[SdsSection15MaterialCreate]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection15Update(SdsSection15Base):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    law: str
    regulation1: str
    regulation2: str
    regulation3: str
    regulation4: str
    regulation5: str
    applicable: bool
    material_list: List[SdsSection15MaterialUpdate]
    deleted_at: Optional[datetime] = None
