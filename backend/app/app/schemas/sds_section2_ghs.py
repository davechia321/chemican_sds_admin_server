from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class SdsSection2GhsBase(BaseModel):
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
    sds_id: str
    sds_product_id: int
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2GhsCreate(SdsSection2GhsBase):
    id: Optional[int] = None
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
    sds_id: str
    sds_product_id: int
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection2GhsUpdate(SdsSection2GhsBase):
    id: Optional[int]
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
    sds_id: str
    sds_product_id: int
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2GhsDelete(SdsSection2GhsBase):
    id: Optional[int] = None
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
    sds_id: str
    sds_product_id: int
    deleted_at: Optional[datetime] = None


class SdsSection2GhsInDBBase(SdsSection2GhsBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsSection2Ghs(SdsSection2GhsInDBBase):
    pass


# Additional properties stored in DB
class SdsSection2GhsInDB(SdsSection2GhsInDBBase):
    hashed_password: str


# Shared properties
class SdsSection2GhsReproductiveToxicityBase(BaseModel):
    text: str
    sds_id: str
    sds_product_id: Optional[int]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2GhsReproductiveToxicityCreate(SdsSection2GhsReproductiveToxicityBase):
    id: Optional[int]
    text: str
    sds_id: str
    sds_product_id: Optional[int]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection2GhsReproductiveToxicityUpdate(SdsSection2GhsReproductiveToxicityBase):
    id: Optional[int]
    text: str
    sds_id: str
    sds_product_id: Optional[int]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2GhsReproductiveToxicityDelete(SdsSection2GhsReproductiveToxicityBase):
    id: Optional[int]
    text: str
    sds_id: str
    sds_product_id: Optional[int]
    deleted_at: Optional[datetime] = None


class SdsSection2GhsReproductiveToxicityInDBBase(
    SdsSection2GhsReproductiveToxicityBase
):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsSection2GhsReproductiveToxicity(SdsSection2GhsReproductiveToxicityBase):
    pass


# Additional properties stored in DB
class SdsSection2GhsReproductiveToxicityInDB(SdsSection2GhsReproductiveToxicityBase):
    hashed_password: str


# Shared properties
class SdsSection2GhsToxicitySingleExposureBase(BaseModel):
    text: str
    sds_id: str
    sds_product_id: Optional[int]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2GhsToxicitySingleExposureCreate(
    SdsSection2GhsToxicitySingleExposureBase
):
    id: Optional[int]
    text: str
    sds_id: str
    sds_product_id: Optional[int]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection2GhsToxicitySingleExposureUpdate(
    SdsSection2GhsToxicitySingleExposureBase
):
    id: Optional[int]
    text: str
    sds_id: str
    sds_product_id: Optional[int]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2GhsToxicitySingleExposureDelete(
    SdsSection2GhsToxicitySingleExposureBase
):
    id: Optional[int]
    text: str
    sds_id: str
    sds_product_id: Optional[int]
    deleted_at: Optional[datetime] = None


class SdsSection2GhsToxicitySingleExposureInDBBase(
    SdsSection2GhsToxicitySingleExposureBase
):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsSection2GhsToxicitySingleExposure(SdsSection2GhsToxicitySingleExposureBase):
    pass


# Additional properties stored in DB
class SdsSection2GhsToxicitySingleExposureInDB(
    SdsSection2GhsToxicitySingleExposureBase
):
    hashed_password: str


# Shared properties
class SdsSection2GhsToxicityRepeatedExposureBase(BaseModel):
    text: str
    sds_id: str
    sds_product_id: Optional[int]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2GhsToxicityRepeatedExposureCreate(
    SdsSection2GhsToxicityRepeatedExposureBase
):
    id: Optional[int]
    text: str
    sds_id: str
    sds_product_id: Optional[int]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection2GhsToxicityRepeatedExposureUpdate(
    SdsSection2GhsToxicityRepeatedExposureBase
):
    id: Optional[int]
    text: str
    sds_id: str
    sds_product_id: Optional[int]
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2GhsToxicityRepeatedExposureDelete(
    SdsSection2GhsToxicityRepeatedExposureBase
):
    id: Optional[int]
    text: str
    sds_id: str
    sds_product_id: Optional[int]
    deleted_at: Optional[datetime] = None


class SdsSection2GhsToxicityRepeatedExposureInDBBase(
    SdsSection2GhsToxicityRepeatedExposureBase
):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsSection2GhsToxicityRepeatedExposure(
    SdsSection2GhsToxicityRepeatedExposureBase
):
    pass


# Additional properties stored in DB
class SdsSection2GhsToxicityRepeatedExposureInDB(
    SdsSection2GhsToxicityRepeatedExposureBase
):
    hashed_password: str
