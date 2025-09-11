from datetime import datetime
from typing import List, Optional

from app.schemas.base import BaseSchema

from app.schemas.sds_section1 import (SdsSection1ImporterBase,
                                      SdsSection1ImporterCreate,
                                      SdsSection1ImporterResponse,
                                      SdsSection1ImporterUpdate,
                                      SdsSection1ManufacturerBase,
                                      SdsSection1ManufacturerCreate,
                                      SdsSection1ManufacturerResponse,
                                      SdsSection1ManufacturerUpdate)
from app.schemas.sds_section2 import (
    SdsSection2Base,
    SdsSection2Create,
    SdsSection2Update,
)
from app.schemas.sds_section2_label import (
    SdsSection2LabelBase,
    SdsSection2LabelCreate,
    SdsSection2LabelUpdate,
)
from app.schemas.sds_section3 import (  # noqa
    SdsSection3Base,
    SdsSection3Create,
    SdsSection3Update,
)
from app.schemas.sds_section8 import (
    SdsSection8ACGIHBase,
    SdsSection8ACGIHCreate,
    SdsSection8ACGIHUpdate,
    SdsSection8DNELDMELBase,
    SdsSection8DNELDMELCreate,
    SdsSection8DNELDMELUpdate,
    SdsSection8JSOHBase,
    SdsSection8JSOHCreate,
    SdsSection8JSOHUpdate,
)
from app.schemas.sds_section9 import (
    SdsSection9Base,
    SdsSection9Create,
    SdsSection9Update,
    SdsSection9BoilingPointBase,
    SdsSection9BoilingPointCreate,
    SdsSection9BoilingPointUpdate,
    SdsSection9FlashPointBase,
    SdsSection9FlashPointCreate,
    SdsSection9FlashPointUpdate,
)
from app.schemas.sds_section15 import (  # noqa
    SdsSection15Base,
    SdsSection15Create,
    SdsSection15Update,
)


# Shared properties
class SdsProductBase(BaseSchema):
    name: str
    recommended_use: Optional[str] = None
    restrictions: Optional[str] = None
    recommended_use_restrictions: Optional[str] = None
    sds_section1_manufacturers: List[SdsSection1ManufacturerBase]
    sds_section1_importers: List[SdsSection1ImporterBase]
    sds_section2_label: SdsSection2LabelBase
    sds_section2_list: List[SdsSection2Base]
    sds_section3: SdsSection3Base
    sds_section8_acgih_list: List[SdsSection8ACGIHBase] = []
    sds_section8_dnel_dmel_list: List[SdsSection8DNELDMELBase] = []
    sds_section8_jsoh_list: List[SdsSection8JSOHBase] = []
    sds_section9_list: List[SdsSection9Base]
    sds_section9_flash_point_list: list[SdsSection9FlashPointBase] = []
    sds_section9_boiling_point_list: list[SdsSection9BoilingPointBase] = []
    sds_section15_list: List[SdsSection15Base] = []
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsProductResponse(SdsProductBase):
    id: int
    sds_id: str
    name: str
    sds_section1_manufacturers: List[SdsSection1ManufacturerResponse]
    sds_section1_importers: List[SdsSection1ImporterResponse]
    sds_section2_label: SdsSection2LabelBase
    sds_section2_list: List[SdsSection2Base] = []
    sds_section3: SdsSection3Base
    sds_section8_acgih_list: List[SdsSection8ACGIHBase] = []
    sds_section8_dnel_dmel_list: List[SdsSection8DNELDMELBase] = []
    sds_section8_jsoh_list: List[SdsSection8JSOHBase] = []
    sds_section9_list: List[SdsSection9Base]
    sds_section9_flash_point_list: list[SdsSection9FlashPointBase] = []
    sds_section9_boiling_point_list: list[SdsSection9BoilingPointBase] = []
    sds_section15_list: List[SdsSection15Base] = []
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsProductCreate(SdsProductBase):
    id: Optional[int] = None
    sds_id: str
    sds_section1_manufacturers: List[SdsSection1ManufacturerCreate] = []
    sds_section1_importers: List[SdsSection1ImporterCreate] = []
    sds_section2_label: SdsSection2LabelCreate
    sds_section2_list: List[SdsSection2Create]
    sds_section3: SdsSection3Create
    sds_section8_acgih_list: List[SdsSection8ACGIHCreate] = []
    sds_section8_dnel_dmel_list: List[SdsSection8DNELDMELCreate] = []
    sds_section8_jsoh_list: List[SdsSection8JSOHCreate] = []
    sds_section9_list: List[SdsSection9Create] = []
    sds_section9_flash_point_list: List[SdsSection9FlashPointCreate] = []
    sds_section9_boiling_point_list: List[SdsSection9BoilingPointCreate] = []
    sds_section15_list: List[SdsSection15Create] = []
    deleted_at: Optional[datetime] = None
    pass


# Properties to receive via API on update
class SdsProductUpdate(SdsProductBase):
    id: Optional[int] = None
    sds_id: str
    sds_section1_manufacturers: List[SdsSection1ManufacturerUpdate] = []
    sds_section1_importers: List[SdsSection1ImporterUpdate] = []
    sds_section2_label: SdsSection2LabelUpdate
    sds_section2_list: List[SdsSection2Update]
    sds_section3: SdsSection3Update
    sds_section8_acgih_list: List[SdsSection8ACGIHUpdate] = []
    sds_section8_dnel_dmel_list: List[SdsSection8DNELDMELUpdate] = []
    sds_section8_jsoh_list: List[SdsSection8JSOHUpdate] = []
    sds_section9_list: List[SdsSection9Update] = []
    sds_section9_flash_point_list: List[SdsSection9FlashPointUpdate] = []
    sds_section9_boiling_point_list: List[SdsSection9BoilingPointUpdate] = []
    sds_section15_list: List[SdsSection15Update] = []
    deleted_at: Optional[datetime] = None
    pass
