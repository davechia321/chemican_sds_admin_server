from datetime import date, datetime
from typing import List, Optional

from app.schemas.sds_product import SdsProductBase, SdsProductCreate, SdsProductUpdate
from app.schemas.sds_section2_ghs import (
    SdsSection2GhsBase,
    SdsSection2GhsCreate,
    SdsSection2GhsReproductiveToxicityBase,
    SdsSection2GhsReproductiveToxicityCreate,
    SdsSection2GhsReproductiveToxicityUpdate,
    SdsSection2GhsToxicityRepeatedExposureBase,
    SdsSection2GhsToxicityRepeatedExposureCreate,
    SdsSection2GhsToxicityRepeatedExposureUpdate,
    SdsSection2GhsToxicitySingleExposureBase,
    SdsSection2GhsToxicitySingleExposureCreate,
    SdsSection2GhsToxicitySingleExposureUpdate,
    SdsSection2GhsUpdate,
)
from app.schemas.sds_section2_label import (
    SdsSection2LabelBase,
    SdsSection2LabelCreate,
    SdsSection2LabelUpdate,
)
from app.schemas.sds_section8 import (
    SdsSection8Base,
    SdsSection8Create,
    SdsSection8Update,
)
from app.schemas.sds_section14 import (
    SdsSection14Base,
    SdsSection14Create,
    SdsSection14Update,
)
from app.schemas.sds_type import (
    SdsTypeBase,
    SdsTypeCreate,
    SdsTypeUpdate,
)
from pydantic import BaseModel


# Shared properties
class SdsBase(BaseModel):
    uuid: str
    name: str
    timestamp: int
    company_id: str
    company_name: str = ""
    updated_by: str
    note: str
    status_id: int
    sds_products: List[SdsProductBase]
    sds_section2_label: Optional[SdsSection2LabelBase]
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
    sds_section8_list: List[SdsSection8Base]
    sds_section14: SdsSection14Base
    sds_type: Optional[SdsTypeBase] = None
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsCreate(SdsBase):
    name: str
    timestamp: int
    company_id: str
    company_name: str = ""
    updated_by: str
    note: str
    status_id: int
    sds_products: List[SdsProductCreate]
    sds_section2_label: Optional[SdsSection2LabelCreate]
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
    sds_section8_list: List[SdsSection8Create]
    sds_section14: SdsSection14Create
    sds_type: Optional[SdsTypeCreate] = None
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsUpdate(SdsBase):
    name: str
    timestamp: int
    company_id: str
    company_name: str = ""
    updated_by: str
    note: str
    status_id: int
    sds_products: List[SdsProductUpdate]
    sds_section2_label: Optional[SdsSection2LabelUpdate]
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
    sds_section8_list: List[SdsSection8Update]
    sds_section14: SdsSection14Update
    sds_type: Optional[SdsTypeUpdate] = None
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    deleted_at: Optional[datetime] = None


class SdsUpdateStatusId(BaseModel):
    status_id: int


class SdsFile(BaseModel):
    sds_uuid: str
    filename: str
    upload_filename: str
    timestamp: int
    gcs_signed_url: Optional[str] = None
    note: Optional[str] = None


class SdsFileResponse(SdsFile):
    class Config:
        orm_mode = True


class SdsInDBBase(SdsBase):
    uuid: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class Sds(SdsInDBBase):
    pass


# Additional properties stored in DB
class SdsInDB(SdsInDBBase):
    hashed_password: str
