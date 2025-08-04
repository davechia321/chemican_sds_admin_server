from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


# Shared properties
class SdsSectionUpdatedByAiBase(BaseSchema):
    is_updated_product: bool
    is_updated_section0: bool
    is_updated_section1: bool
    is_updated_section2_ghs: bool
    is_updated_section2_label: bool
    is_updated_section3: bool
    is_updated_section8: bool
    is_updated_section8_acgih: bool
    is_updated_section8_jsoh: bool
    is_updated_section8_dnel_dmel: bool
    is_updated_section9: bool
    is_updated_section14: bool
    is_updated_section15: bool
    is_data_copied_via_sds_hash: bool
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSectionUpdatedByAiResponse(SdsSectionUpdatedByAiBase):
    id: int
    sds_id: str
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSectionUpdatedByAiCreate(SdsSectionUpdatedByAiBase):
    id: Optional[int] = None
    sds_id: str
    pass


# Properties to receive via API on update
class SdsSectionUpdatedByAiUpdate(SdsSectionUpdatedByAiBase):
    id: Optional[int] = None
    sds_id: str
    pass
