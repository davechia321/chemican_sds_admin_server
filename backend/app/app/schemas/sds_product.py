from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel

from app.schemas.sds_section1 import (SdsSection1ImporterBase,
                                      SdsSection1ImporterCreate,
                                      SdsSection1ImporterDelete,
                                      SdsSection1ImporterUpdate,
                                      SdsSection1ManufacturerBase,
                                      SdsSection1ManufacturerCreate,
                                      SdsSection1ManufacturerDelete,
                                      SdsSection1ManufacturerUpdate)
from app.schemas.sds_section2_ghs import (
    SdsSection2GhsBase, SdsSection2GhsCreate, SdsSection2GhsDelete,
    SdsSection2GhsReproductiveToxicityBase,
    SdsSection2GhsReproductiveToxicityCreate,
    SdsSection2GhsReproductiveToxicityDelete,
    SdsSection2GhsReproductiveToxicityUpdate,
    SdsSection2GhsToxicityRepeatedExposureBase,
    SdsSection2GhsToxicityRepeatedExposureCreate,
    SdsSection2GhsToxicityRepeatedExposureDelete,
    SdsSection2GhsToxicityRepeatedExposureUpdate,
    SdsSection2GhsToxicitySingleExposureBase,
    SdsSection2GhsToxicitySingleExposureCreate,
    SdsSection2GhsToxicitySingleExposureDelete,
    SdsSection2GhsToxicitySingleExposureUpdate,
    SdsSection2GhsUpdate,
)
from app.schemas.sds_section2_label import (
    SdsSection2LabelBase,
    SdsSection2LabelCreate,
    SdsSection2LabelDelete,
    SdsSection2LabelUpdate,
)
from app.schemas.sds_section3 import ( # noqa
    SdsSection3Base,
    SdsSection3Create,
    SdsSection3Delete,
    SdsSection3Update,
)
from app.schemas.sds_section8 import (
    SdsSection8ACGIHBase,
    SdsSection8ACGIHCreate,
    SdsSection8ACGIHDelete,
    SdsSection8ACGIHUpdate,
    SdsSection8DNELDMELBase,
    SdsSection8DNELDMELCreate,
    SdsSection8DNELDMELDelete,
    SdsSection8DNELDMELUpdate,
    SdsSection8JSOHBase,
    SdsSection8JSOHCreate,
    SdsSection8JSOHDelete,
    SdsSection8JSOHUpdate,
)
from app.schemas.sds_section9 import (
    SdsSection9Base,
    SdsSection9Create,
    SdsSection9Delete,
    SdsSection9Update,
    SdsSection9BoilingPointBase,
    SdsSection9BoilingPointCreate,
    SdsSection9BoilingPointDelete,
    SdsSection9BoilingPointUpdate,
    SdsSection9FlashPointBase,
    SdsSection9FlashPointCreate,
    SdsSection9FlashPointDelete,
    SdsSection9FlashPointUpdate,
)
from app.schemas.sds_section15 import ( # noqa
    SdsSection15Base,
    SdsSection15Update,
    SdsSection15CasDelete,
    SdsSection15Delete,
)


# Shared properties
class SdsProductBase(BaseModel):
    name: str
    sds_id: str
    sds_section1_manufacturers: List[SdsSection1ManufacturerBase]
    sds_section1_importers: List[SdsSection1ImporterBase]
    sds_section2_label: SdsSection2LabelBase
    sds_section2_ghs: SdsSection2GhsBase
    sds_section2_ghs_reproductive_toxicities: List[
        SdsSection2GhsReproductiveToxicityBase
    ]
    sds_section2_ghs_toxicity_repeated_exposures: List[
        SdsSection2GhsToxicityRepeatedExposureBase
    ]
    sds_section2_ghs_toxicity_single_exposures: List[
        SdsSection2GhsToxicitySingleExposureBase
    ]
    sds_section3: SdsSection3Base
    sds_section8_acgih_list: List[SdsSection8ACGIHBase] = []
    sds_section8_dnel_dmel_list: List[SdsSection8DNELDMELBase] = []
    sds_section8_jsoh_list: List[SdsSection8JSOHBase] = []
    sds_section9_list: List[SdsSection9Base]
    sds_section9_flash_point_list: list[SdsSection9FlashPointBase] = []
    sds_section9_boiling_point_list: list[SdsSection9BoilingPointBase] = []
    sds_section15_list: List[SdsSection15Base] = []
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsProductCreate(SdsProductBase):
    id: Optional[int] = None
    name: str
    sds_id: str
    sds_section1_manufacturers: List[SdsSection1ManufacturerCreate]
    sds_section1_importers: List[SdsSection1ImporterCreate]
    sds_section2_label: SdsSection2LabelCreate
    sds_section2_ghs: SdsSection2GhsCreate
    sds_section2_ghs_reproductive_toxicities: List[
        SdsSection2GhsReproductiveToxicityCreate
    ]
    sds_section2_ghs_toxicity_repeated_exposures: List[
        SdsSection2GhsToxicityRepeatedExposureCreate
    ]
    sds_section2_ghs_toxicity_single_exposures: List[
        SdsSection2GhsToxicitySingleExposureCreate
    ]
    sds_section3: SdsSection3Create
    sds_section8_acgih_list: List[SdsSection8ACGIHCreate] = []
    sds_section8_dnel_dmel_list: List[SdsSection8DNELDMELCreate] = []
    sds_section8_jsoh_list: List[SdsSection8JSOHCreate] = []
    sds_section9_list: List[SdsSection9Create]
    sds_section9_flash_point_list: list[SdsSection9FlashPointCreate] = []
    sds_section9_boiling_point_list: list[SdsSection9BoilingPointCreate] = []
    sds_section15_list: List[SdsSection15Base] = []
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsProductUpdate(SdsProductBase):
    id: Optional[int]
    name: str
    sds_id: str
    sds_section1_manufacturers: List[SdsSection1ManufacturerUpdate]
    sds_section1_importers: List[SdsSection1ImporterUpdate]
    sds_section2_label: SdsSection2LabelUpdate
    sds_section2_ghs: SdsSection2GhsUpdate
    sds_section2_ghs_reproductive_toxicities: List[
        SdsSection2GhsReproductiveToxicityUpdate
    ]
    sds_section2_ghs_toxicity_repeated_exposures: List[
        SdsSection2GhsToxicityRepeatedExposureUpdate
    ]
    sds_section2_ghs_toxicity_single_exposures: List[
        SdsSection2GhsToxicitySingleExposureUpdate
    ]
    sds_section3: SdsSection3Update
    sds_section8_acgih_list: List[SdsSection8ACGIHUpdate] = []
    sds_section8_dnel_dmel_list: List[SdsSection8DNELDMELUpdate] = []
    sds_section8_jsoh_list: List[SdsSection8JSOHUpdate] = []
    sds_section9_list: List[SdsSection9Update]
    sds_section9_flash_point_list: list[SdsSection9FlashPointUpdate] = []
    sds_section9_boiling_point_list: list[SdsSection9BoilingPointUpdate] = []
    sds_section15_list: List[SdsSection15Update] = []
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsProductDelete(SdsProductBase):
    id: Optional[int] = None
    name: str
    sds_id: str
    sds_section1_manufacturers: List[SdsSection1ManufacturerDelete]
    sds_section1_importers: List[SdsSection1ImporterDelete]
    sds_section2_label: SdsSection2LabelDelete
    sds_section2_ghs: SdsSection2GhsDelete
    sds_section2_ghs_reproductive_toxicities: List[
        SdsSection2GhsReproductiveToxicityDelete
    ]
    sds_section2_ghs_toxicity_repeated_exposures: List[
        SdsSection2GhsToxicityRepeatedExposureDelete
    ]
    sds_section2_ghs_toxicity_single_exposures: List[
        SdsSection2GhsToxicitySingleExposureDelete
    ]
    sds_section3: SdsSection3Delete
    sds_section8_acgih_list: List[SdsSection8ACGIHDelete] = []
    sds_section8_dnel_dmel_list: List[SdsSection8DNELDMELDelete] = []
    sds_section8_jsoh_list: List[SdsSection8JSOHDelete] = []
    sds_section9_list: List[SdsSection9Delete]
    sds_section9_flash_point_list: list[SdsSection9FlashPointDelete] = []
    sds_section9_boiling_point_list: list[SdsSection9BoilingPointDelete] = []
    sds_section15_list: List[SdsSection15Base] = []
    deleted_at: Optional[datetime] = None


class SdsProductInDBBase(SdsProductBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsProduct(SdsProductInDBBase):
    pass


# Additional properties stored in DB
class SdsProductInDB(SdsProductInDBBase):
    hashed_password: str


class SdsProductInDBBaseForUser(BaseModel):
    id: Optional[int] = None
    name: str

    class Config:
        orm_mode = True