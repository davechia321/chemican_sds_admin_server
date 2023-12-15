from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


# Shared properties
class SdsSection2GhsBase(BaseSchema):
    explosives: str
    flammable_gases: str
    aerosols: str
    oxidizing_gases: str
    gases_under_pressure: str
    flammable_liquids: str
    flammable_solids: str
    self_reactive: str
    pyrophoric_liquids: str
    pyrophoric_solids: str
    self_heating: str
    substances_and_mixtures: str
    oxidizing_liquids: str
    oxidizing_solids: str
    organic_peroxides: str
    corrosive_to_metals: str
    desensitized_explosives: str
    acute_toxicity_oral: str
    acute_toxicity_dermal: str
    acute_toxicity_inhalation_gases: str
    acute_toxicity_inhalation_vapours: str
    acute_toxicity_inhalation_dusts: str
    acute_toxicity_inhalation_mists: str
    skin_corrosion_irritation: str
    serious_eye_damage_irritation: str
    respiratory_sensitization: str
    skin_sensitization: str
    germ_cell_mutagenicity: str
    carcinogenicity: str
    aspiration_hazard: str
    hazardous_to_the_aquatic_environment_acute: str
    hazardous_to_the_aquatic_environment_long_term: str
    hazardous_to_the_ozone_layer: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection2GhsResponse(SdsSection2GhsBase):
    id: int
    sds_id: str
    sds_product_id: int
    explosives: str
    flammable_gases: str
    aerosols: str
    oxidizing_gases: str
    gases_under_pressure: str
    flammable_liquids: str
    flammable_solids: str
    self_reactive: str
    pyrophoric_liquids: str
    pyrophoric_solids: str
    self_heating: str
    substances_and_mixtures: str
    oxidizing_liquids: str
    oxidizing_solids: str
    organic_peroxides: str
    corrosive_to_metals: str
    desensitized_explosives: str
    acute_toxicity_oral: str
    acute_toxicity_dermal: str
    acute_toxicity_inhalation_gases: str
    acute_toxicity_inhalation_vapours: str
    acute_toxicity_inhalation_dusts: str
    acute_toxicity_inhalation_mists: str
    skin_corrosion_irritation: str
    serious_eye_damage_irritation: str
    respiratory_sensitization: str
    skin_sensitization: str
    germ_cell_mutagenicity: str
    carcinogenicity: str
    aspiration_hazard: str
    hazardous_to_the_aquatic_environment_acute: str
    hazardous_to_the_aquatic_environment_long_term: str
    hazardous_to_the_ozone_layer: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2GhsCreate(SdsSection2GhsBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
    pass


# Properties to receive via API on update
class SdsSection2GhsUpdate(SdsSection2GhsBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
    pass


# Shared properties
class SdsSection2GhsReproductiveToxicityBase(BaseSchema):
    text: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection2GhsReproductiveToxicityResponse(
    SdsSection2GhsReproductiveToxicityBase
):
    id: int
    sds_id: str
    sds_product_id: int
    text: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2GhsReproductiveToxicityCreate(SdsSection2GhsReproductiveToxicityBase):  # noqa E501
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    pass


# Properties to receive via API on update
class SdsSection2GhsReproductiveToxicityUpdate(SdsSection2GhsReproductiveToxicityBase):  # noqa E501
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    deleted_at: Optional[datetime] = None
    pass

# Properties to receive via API on creation


# Shared properties
class SdsSection2GhsToxicitySingleExposureBase(BaseSchema):
    text: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection2GhsToxicitySingleExposureResponse(
    SdsSection2GhsToxicitySingleExposureBase
):
    id: int
    sds_id: str
    sds_product_id: Optional[int]
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection2GhsToxicitySingleExposureCreate(
    SdsSection2GhsToxicitySingleExposureBase
):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    pass


# Properties to receive via API on update
class SdsSection2GhsToxicitySingleExposureUpdate(
    SdsSection2GhsToxicitySingleExposureBase
):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    pass


# Shared properties
class SdsSection2GhsToxicityRepeatedExposureBase(BaseSchema):
    text: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection2GhsToxicityRepeatedExposureResponse(
    SdsSection2GhsToxicityRepeatedExposureBase
):
    id: int
    sds_id: str
    sds_product_id: Optional[int]
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection2GhsToxicityRepeatedExposureCreate(
    SdsSection2GhsToxicityRepeatedExposureBase
):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    pass


# Properties to receive via API on update
class SdsSection2GhsToxicityRepeatedExposureUpdate(
    SdsSection2GhsToxicityRepeatedExposureBase
):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    pass
