from datetime import datetime
from typing import List, Optional
from enum import Enum

from app.schemas.base import BaseSchema


class ApplicableStatus(str, Enum):
    APPLICABLE = "APPLICABLE"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    UNCLEAR = "UNCLEAR"
    NOT_STATED = "NOT_STATED"


# Shared properties
class SdsSection15CasBase(BaseSchema):
    cas_number: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection15CasResponse(SdsSection15CasBase):
    id: int
    sds_id: str
    sds_section15_material_id: int
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection15CasCreate(SdsSection15CasBase):
    id: Optional[int] = None
    sds_id: str
    sds_section15_material_id: Optional[int] = None
    pass


# Properties to receive via API on update
class SdsSection15CasUpdate(SdsSection15CasBase):
    id: Optional[int] = None
    sds_id: str
    sds_section15_material_id: Optional[int] = None
    pass


# Shared properties
class SdsSection15MaterialBase(BaseSchema):
    material_name: str
    cas_list: List[SdsSection15CasBase]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection15MaterialResponse(SdsSection15MaterialBase):
    id: int
    sds_id: str
    sds_section15_id: int
    cas_list: List[SdsSection15CasResponse]
    created_at: datetime
    updated_at: datetime


class SdsSection15MaterialCreate(SdsSection15MaterialBase):
    id: Optional[int] = None
    sds_id: str
    sds_section15_id: Optional[int] = None
    cas_list: List[SdsSection15CasCreate]
    pass


class SdsSection15MaterialUpdate(SdsSection15MaterialBase):
    id: Optional[int] = None
    sds_id: str
    sds_section15_id: Optional[int] = None
    cas_list: List[SdsSection15CasUpdate]
    pass


# Shared properties
class SdsSection15Base(BaseSchema):
    law_id: int
    regulation1_id: int
    regulation2_id: int
    regulation3_id: int
    regulation4_id: int
    regulation5_id: int
    applicable: ApplicableStatus
    text: str
    material_list: List[SdsSection15MaterialBase]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection15Response(SdsSection15Base):
    id: int
    sds_id: str
    sds_product_id: int
    material_list: List[SdsSection15MaterialResponse]
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection15Create(SdsSection15Base):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    material_list: List[SdsSection15MaterialCreate]
    pass


# Properties to receive via API on update
class SdsSection15Update(SdsSection15Base):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    material_list: List[SdsSection15MaterialUpdate]
    pass
