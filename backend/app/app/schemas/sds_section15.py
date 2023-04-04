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
    pass


# Properties to receive via API on update
class SdsSection15CasUpdate(SdsSection15CasBase):
    pass


# Shared properties
class SdsSection15MaterialBase(BaseModel):
    sds_id: Optional[str]
    sds_section15_material_id: Optional[int]
    material_name: str
    cas_list: List[SdsSection15CasBase]
    deleted_at: Optional[datetime] = None


class SdsSection15MaterialCreate(SdsSection15MaterialBase):
    pass


class SdsSection15MaterialUpdate(SdsSection15MaterialBase):
    pass


# Shared properties
class SdsSection15Base(BaseModel):
    sds_id: Optional[str]
    sds_product_id: Optional[str]
    law: Optional[str]
    regulation1: Optional[str]
    regulation2: Optional[str]
    regulation3: Optional[str]
    regulation4: Optional[str]
    regulation5: Optional[str]
    applicable: Optional[bool]
    material_list: List[SdsSection15MaterialBase]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection15Create(SdsSection15Base):
    pass


# Properties to receive via API on update
class SdsSection15Update(SdsSection15Base):
    pass
