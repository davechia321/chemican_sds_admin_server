import re
import traceback
from datetime import datetime
from typing import Any, List, Optional

from app import crud
from app.api import deps
from app.constant.constant import LIMIT
from app.constant.enum import RoleId, StatusId
from app.core.config import settings
from app.libs.query import generateRegexQuery
from app.models.user import User
from app.plugin.dateparser import convertDate
from app.plugin.slack import sendSlackNotification
from app.schemas.assistant_log import (
    AssistantLogBase,
    AssistantLogCreate,
    AssistantLogUpdate,
)
from app.schemas.assistant_log_cross_check import AssistantLogCrossCheckCreate
from app.schemas.sds import SdsBase, SdsUpdate, SdsUpdateStatusId
from app.schemas.sds_product import SdsProductUpdate
from app.schemas.sds_section1 import (
    SdsSection1ImporterUpdate,
    SdsSection1ManufacturerUpdate,
)
from app.schemas.sds_section2_ghs import (
    SdsSection2GhsReproductiveToxicityUpdate,
    SdsSection2GhsToxicityRepeatedExposureUpdate,
    SdsSection2GhsToxicitySingleExposureUpdate,
    SdsSection2GhsUpdate,
)
from app.schemas.sds_section2_label import SdsSection2LabelUpdate
from app.schemas.sds_section3 import SdsSection3CasUpdate, SdsSection3Update
from app.schemas.sds_section8 import (
    SdsSection8Update,
    SdsSection8ACGIHUpdate,
    SdsSection8ACGIHMaterialUpdate,
    SdsSection8ACGIHCasUpdate,
    SdsSection8DNELDMELUpdate,
    SdsSection8DNELDMELMaterialUpdate,
    SdsSection8DNELDMELCasUpdate,
    SdsSection8JSOHUpdate,
    SdsSection8JSOHMaterialUpdate,
    SdsSection8JSOHCasUpdate,
)
from app.schemas.sds_section9 import SdsSection9Update
from app.schemas.sds_section14 import SdsSection14Update
from app.schemas.sds_type import SdsTypeBase
from fastapi import (
    APIRouter,
    Body,
    Depends,
    Form,
    HTTPException,
    Query,
)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

router = APIRouter()


class GetSdsesSdsSdsProductSection3Cas(BaseModel):
    id: int
    cas_number: str
    sds_id: str
    sds_section3_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsesSdsSdsProductSection3(BaseModel):
    id: int
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    sds_id: str
    sds_product_id: str
    sds_section3_cas_list: List[GetSdsesSdsSdsProductSection3Cas]


class GetSdsesSdsSdsProductSection9(BaseModel):
    id: int
    sds_id: str
    sds_product_id: str
    condition: str
    flash_point: str
    physical_condition: str
    form: str
    measurement_method: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsesSdsSdsProductSection1Importer(BaseModel):
    id: int
    name: str
    address: str
    phone: str
    sds_id: str
    sds_product_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsesSdsSdsProductSection1Manufacturer(BaseModel):
    id: int
    name: str
    address: str
    phone: str
    sds_id: str
    sds_product_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsesSdsSdsSection2Label(BaseModel):
    id: int
    sds_id: str
    bomb: bool
    fire: bool
    fire_circle: bool
    gas: bool
    toxic: bool
    corrosion: bool
    exclamation: bool
    health: bool
    environment: bool
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsesSdsSdsSection2Ghs(BaseModel):
    id: int
    sds_id: str
    oxidizing_gases: str
    substances_and_mixtures: str
    acute_toxicity_dermal: str
    respiratory_sensitization: str
    gases_under_pressure: str
    oxidizing_liquids: str
    acute_toxicity_inhalation_gases: str
    skin_sensitization: str
    flammable_liquids: str
    oxidizing_solids: str
    acute_toxicity_inhalation_vapours: str
    germ_cell_mutagenicity: str
    flammable_solids: str
    organic_peroxides: str
    acute_toxicity_inhalation_dusts: str
    carcinogenicity: str
    explosives: str
    self_reactive: str
    corrosive_to_metals: str
    acute_toxicity_inhalation_mists: str
    aspiration_hazard: str
    flammable_gases: str
    pyrophoric_liquids: str
    desensitized_explosives: str
    hazardous_to_the_aquatic_environment_acute: str
    hazardous_to_the_aquatic_environment_long_term: str
    aerosols: str
    pyrophoric_solids: str
    acute_toxicity_oral: str
    skin_corrosion_irritation: str
    hazardous_to_the_ozone_layer: str
    self_heating: str
    serious_eye_damage_irritation: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsesSdsSdsSection2GhsReproductiveToxicity(BaseModel):
    id: int
    sds_id: str
    text: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetSdsesSdsSdsSection2GhsToxicitySingleExposure(BaseModel):
    id: int
    sds_id: str
    text: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetSdsesSdsSdsSection2GhsToxicityRepeatedExposure(BaseModel):
    id: int
    sds_id: str
    text: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetSdsesSdsSdsProduct(BaseModel):
    id: int
    name: str
    sds_id: str
    sds_section2_ghs: GetSdsesSdsSdsSection2Ghs
    sds_section2_label: GetSdsesSdsSdsSection2Label
    sds_section2_ghs_reproductive_toxicities: List[
        GetSdsesSdsSdsSection2GhsReproductiveToxicity
    ]
    sds_section2_ghs_toxicity_single_exposures: List[
        GetSdsesSdsSdsSection2GhsToxicitySingleExposure
    ]
    sds_section2_ghs_toxicity_repeated_exposures: List[
        GetSdsesSdsSdsSection2GhsToxicityRepeatedExposure
    ]
    sds_section3_list: List[GetSdsesSdsSdsProductSection3]
    sds_section9_list: List[GetSdsesSdsSdsProductSection9]
    sds_section1_importers: List[GetSdsesSdsSdsProductSection1Importer]
    sds_section1_manufacturer: List[GetSdsesSdsSdsProductSection1Manufacturer]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetSdsesSdsSdsSection14(BaseModel):
    id: int
    sds_id: str
    un_number: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetSdsesSds(BaseModel):
    id: int
    uuid: str
    name: str
    note: str
    status_id: int
    timestamp: int
    updated_by: str
    company_id: str
    published_at: Optional[datetime]
    revised_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]
    sds_type: Optional[SdsTypeBase]
    sds_section14: GetSdsesSdsSdsSection14
    sds_products: List[GetSdsesSdsSdsProduct]


class GetSdses(BaseModel):
    sdses: List[GetSdsesSds]
    total: int


class UpdateAdminSdsByExcel(BaseModel):
    sdses: SdsBase


class UpdateAdminSdsStartWork(BaseModel):
    sds: SdsBase
    assistant_log: AssistantLogBase


class SdsUpdateBodySection8(BaseModel):
    skin_protection: str


class SdsUpdateBodySection8ACGIHCas(BaseModel):
    cas_number: str


class SdsUpdateBodySection8ACGIHMaterial(BaseModel):
    material_name: str
    cas_list: List[SdsUpdateBodySection8ACGIHCas]


class SdsUpdateBodySection8ACGIH(BaseModel):
    category: str
    ppm: str
    amount: str
    other: str
    material_list: List[SdsUpdateBodySection8ACGIHMaterial]


class SdsUpdateBodySection8DNELDMELCas(BaseModel):
    cas_number: str


class SdsUpdateBodySection8DNELDMELMaterial(BaseModel):
    material_name: str
    cas_list: List[SdsUpdateBodySection8DNELDMELCas]


class SdsUpdateBodySection8DNELDMEL(BaseModel):
    category_user: str
    category_term: str
    category_dust_route: str
    category_measurement: str
    ppm: str
    amount: str
    other: str
    material_list: List[SdsUpdateBodySection8DNELDMELMaterial]


class SdsUpdateBodySection8JSOHCas(BaseModel):
    cas_number: str


class SdsUpdateBodySection8JSOHMaterial(BaseModel):
    material_name: str
    cas_list: List[SdsUpdateBodySection8JSOHCas]


class SdsUpdateBodySection8JSOH(BaseModel):
    category_concentration: str
    category_dust: str
    category_dust_respirable: str
    ppm: str
    amount: str
    other: str
    material_list: List[SdsUpdateBodySection8JSOHMaterial]


class SdsUpdateBodySection3Cas(BaseModel):
    cas_number: str


class SdsUpdateBodySection3(BaseModel):
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    sds_section3_cas_list: List[SdsUpdateBodySection3Cas]


class SdsUpdateBodySection9(BaseModel):
    condition: str
    flash_point: str
    physical_condition: str
    form: str
    measurement_method: str


class SdsUpdateBodyImporter(BaseModel):
    name: str
    address: str
    phone: str


class SdsUpdateBodyManufacturer(BaseModel):
    name: str
    address: str
    phone: str


class SdsUpdateBodySection2Label(BaseModel):
    bomb: bool
    fire: bool
    fire_circle: bool
    gas: bool
    toxic: bool
    corrosion: bool
    exclamation: bool
    health: bool
    environment: bool
    signal_words: str


class SdsUpdateBodySection2Ghs(BaseModel):
    oxidizing_gases: str
    substances_and_mixtures: str
    acute_toxicity_dermal: str
    respiratory_sensitization: str
    gases_under_pressure: str
    oxidizing_liquids: str
    acute_toxicity_inhalation_gases: str
    skin_sensitization: str
    flammable_liquids: str
    oxidizing_solids: str
    acute_toxicity_inhalation_vapours: str
    germ_cell_mutagenicity: str
    flammable_solids: str
    organic_peroxides: str
    acute_toxicity_inhalation_dusts: str
    carcinogenicity: str
    explosives: str
    self_reactive: str
    corrosive_to_metals: str
    acute_toxicity_inhalation_mists: str
    aspiration_hazard: str
    flammable_gases: str
    pyrophoric_liquids: str
    desensitized_explosives: str
    hazardous_to_the_aquatic_environment_acute: str
    hazardous_to_the_aquatic_environment_long_term: str
    aerosols: str
    pyrophoric_solids: str
    acute_toxicity_oral: str
    skin_corrosion_irritation: str
    hazardous_to_the_ozone_layer: str
    self_heating: str
    serious_eye_damage_irritation: str


class SdsUpdateBodySection2ReproductiveToxicity(BaseModel):
    text: str


class SdsUpdateBodySection2ToxicitySingleExposure(BaseModel):
    text: str


class SdsUpdateBodySection2ToxicityRepeatedExposure(BaseModel):
    text: str


class SdsUpdateBodyProduct(BaseModel):
    name: str
    sds_section2_label: SdsUpdateBodySection2Label
    sds_section2_ghs: SdsUpdateBodySection2Ghs
    sds_section2_ghs_reproductive_toxicities: List[
        SdsUpdateBodySection2ReproductiveToxicity
    ]
    sds_section2_ghs_toxicity_single_exposures: List[
        SdsUpdateBodySection2ToxicitySingleExposure
    ]
    sds_section2_ghs_toxicity_repeated_exposures: List[
        SdsUpdateBodySection2ToxicityRepeatedExposure
    ]
    sds_section3_list: List[SdsUpdateBodySection3]
    sds_section8_acgih_list: List[SdsUpdateBodySection8ACGIH]
    sds_section8_dnel_dmel_list: List[SdsUpdateBodySection8DNELDMEL]
    sds_section8_jsoh_list: List[SdsUpdateBodySection8JSOH]
    sds_section9_list: List[SdsUpdateBodySection9]
    importers: List[SdsUpdateBodyImporter]
    manufacturers: List[SdsUpdateBodyManufacturer]


class UpdateSdsSdsProductSection3Cas(BaseModel):
    id: int
    cas_number: str
    sds_id: str
    sds_section3_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class UpdateSdsSdsProductSection3(BaseModel):
    id: int
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    sds_id: str
    sds_product_id: str
    sds_section3_cas_list: List[UpdateSdsSdsProductSection3Cas]


class UpdateSdsSdsProductSection9(BaseModel):
    id: int
    sds_id: str
    sds_product_id: str
    condition: str
    flash_point: str
    physical_condition: str
    form: str
    measurement_method: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class UpdateSdsSection8(BaseModel):
    skin_protection: str


class UpdateSdsSection8ACGIH(BaseModel):
    category: str
    ppm: str
    amount: str
    other: str
    material_name: str
    cas_number: str


class UpdateSdsSection8DNELDMEL(BaseModel):
    category_user: str
    category_term: str
    category_dust_route: str
    category_measurement: str
    ppm: str
    amount: str
    other: str
    material_name: str
    cas_number: str


class UpdateSdsSection8JSOH(BaseModel):
    category_concentration: str
    category_dust: str
    category_dust_respirable: str
    ppm: str
    amount: str
    other: str
    material_name: str
    cas_number: str


class UpdateSdsSdsProductSection1Importer(BaseModel):
    id: int
    name: str
    address: str
    phone: str
    sds_id: str
    sds_product_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class UpdateSdsSdsProductSection1Manufacturer(BaseModel):
    id: int
    name: str
    address: str
    phone: str
    sds_id: str
    sds_product_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class UpdateSdsSdsSection2Label(BaseModel):
    id: int
    sds_id: str
    bomb: bool
    fire: bool
    fire_circle: bool
    gas: bool
    toxic: bool
    corrosion: bool
    exclamation: bool
    health: bool
    environment: bool
    signal_words: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class UpdateSdsSdsSection2Ghs(BaseModel):
    id: int
    sds_id: str
    oxidizing_gases: str
    substances_and_mixtures: str
    acute_toxicity_dermal: str
    respiratory_sensitization: str
    gases_under_pressure: str
    oxidizing_liquids: str
    acute_toxicity_inhalation_gases: str
    skin_sensitization: str
    flammable_liquids: str
    oxidizing_solids: str
    acute_toxicity_inhalation_vapours: str
    germ_cell_mutagenicity: str
    flammable_solids: str
    organic_peroxides: str
    acute_toxicity_inhalation_dusts: str
    carcinogenicity: str
    explosives: str
    self_reactive: str
    corrosive_to_metals: str
    acute_toxicity_inhalation_mists: str
    aspiration_hazard: str
    flammable_gases: str
    pyrophoric_liquids: str
    desensitized_explosives: str
    hazardous_to_the_aquatic_environment_acute: str
    hazardous_to_the_aquatic_environment_long_term: str
    aerosols: str
    pyrophoric_solids: str
    acute_toxicity_oral: str
    skin_corrosion_irritation: str
    hazardous_to_the_ozone_layer: str
    self_heating: str
    serious_eye_damage_irritation: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class UpdateSdsSdsSection2GhsReproductiveToxicity(BaseModel):
    id: int
    sds_id: str
    text: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class UpdateSdsSdsSection2GhsToxicitySingleExposure(BaseModel):
    id: int
    sds_id: str
    text: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class UpdateSdsSdsSection2GhsToxicityRepeatedExposure(BaseModel):
    id: int
    sds_id: str
    text: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class UpdateSdsSdsProduct(BaseModel):
    id: int
    name: str
    sds_id: str
    sds_section2_ghs: UpdateSdsSdsSection2Ghs
    sds_section2_label: UpdateSdsSdsSection2Label
    sds_section2_ghs_reproductive_toxicities: List[
        UpdateSdsSdsSection2GhsReproductiveToxicity
    ]
    sds_section2_ghs_toxicity_single_exposures: List[
        UpdateSdsSdsSection2GhsToxicitySingleExposure
    ]
    sds_section2_ghs_toxicity_repeated_exposures: List[
        UpdateSdsSdsSection2GhsToxicityRepeatedExposure
    ]
    sds_section3_list: List[UpdateSdsSdsProductSection3]
    sds_section9_list: List[UpdateSdsSdsProductSection9]
    sds_section8_acgih_list: List[UpdateSdsSection8ACGIH]
    sds_section8_dnel_dmel_list: List[UpdateSdsSection8DNELDMEL]
    sds_section8_jsoh_list: List[UpdateSdsSection8JSOH]
    sds_section1_importers: List[UpdateSdsSdsProductSection1Importer]
    sds_section1_manufacturer: List[UpdateSdsSdsProductSection1Manufacturer]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class UpdateSdsSdsSection14(BaseModel):
    id: int
    sds_id: str
    un_number: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class UpdateSdsSds(BaseModel):
    id: int
    uuid: str
    name: str
    note: str
    status_id: int
    timestamp: int
    updated_by: str
    company_id: str
    published_at: Optional[datetime]
    revised_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]
    sds_section8_list: List[SdsUpdateBodySection8]
    sds_section14: UpdateSdsSdsSection14
    sds_products: List[UpdateSdsSdsProduct]


class UpdateSds(BaseModel):
    sds: UpdateSdsSds


class GetSdsSdsProductSection3Cas(BaseModel):
    id: int
    cas_number: str
    sds_id: str
    sds_section3_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsSdsProductSection3(BaseModel):
    id: int
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    sds_id: str
    sds_product_id: str
    sds_section3_cas_list: List[GetSdsSdsProductSection3Cas]


class GetSdsSection8(BaseModel):
    id: int
    skin_protection: str


class GetSdsSection8ACGIHCas(BaseModel):
    id: int
    sds_id: str
    sds_section8_acgih_material_id: str
    cas_number: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsSection8ACGIHMaterial(BaseModel):
    id: int
    sds_id: str
    sds_section8_acgih_id: str
    material_name: str
    cas_list: List
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsSection8ACGIH(BaseModel):
    id: int
    sds_product_id: int
    category: str
    ppm: str
    amount: str
    other: str
    material_list: List[GetSdsSection8ACGIHMaterial]


class GetSdsSection8DNELDMELCas(BaseModel):
    id: int
    sds_id: str
    sds_section8_dnel_dmel_material_id: str
    cas_number: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsSection8DNELDMELMaterial(BaseModel):
    id: int
    sds_id: str
    sds_section8_dnel_dmel_id: str
    material_name: str
    cas_list: List[GetSdsSection8DNELDMELCas]
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsSection8DNELDMEL(BaseModel):
    id: int
    sds_product_id: int
    category_user: str
    category_term: str
    category_dust_route: str
    category_measurement: str
    ppm: str
    amount: str
    other: str
    material_list: List[GetSdsSection8DNELDMELMaterial]


class GetSdsSection8JSOHCas(BaseModel):
    id: int
    sds_id: str
    sds_section8_jsoh_material_id: str
    cas_number: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsSection8JSOHMaterial(BaseModel):
    id: int
    sds_id: str
    sds_section8_jsoh_id: str
    material_name: str
    cas_list: List[GetSdsSection8JSOHCas]
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsSection8JSOH(BaseModel):
    id: int
    sds_product_id: int
    category_concentration: str
    category_dust: str
    category_dust_respirable: str
    ppm: str
    amount: str
    other: str
    material_list: List[GetSdsSection8JSOHMaterial]


class GetSdsSdsProductSection9(BaseModel):
    id: int
    sds_id: str
    sds_product_id: str
    condition: str
    flash_point: str
    physical_condition: str
    form: str
    measurement_method: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsSdsProductSection1Importer(BaseModel):
    id: int
    name: str
    address: str
    phone: str
    sds_id: str
    sds_product_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsSdsProductSection1Manufacturer(BaseModel):
    id: int
    name: str
    address: str
    phone: str
    sds_id: str
    sds_product_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsSdsSection2Label(BaseModel):
    id: int
    sds_id: str
    bomb: bool
    fire: bool
    fire_circle: bool
    gas: bool
    toxic: bool
    corrosion: bool
    exclamation: bool
    health: bool
    environment: bool
    signal_words: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsSdsSection2Ghs(BaseModel):
    id: int
    sds_id: str
    oxidizing_gases: str
    substances_and_mixtures: str
    acute_toxicity_dermal: str
    respiratory_sensitization: str
    gases_under_pressure: str
    oxidizing_liquids: str
    acute_toxicity_inhalation_gases: str
    skin_sensitization: str
    flammable_liquids: str
    oxidizing_solids: str
    acute_toxicity_inhalation_vapours: str
    germ_cell_mutagenicity: str
    flammable_solids: str
    organic_peroxides: str
    acute_toxicity_inhalation_dusts: str
    carcinogenicity: str
    explosives: str
    self_reactive: str
    corrosive_to_metals: str
    acute_toxicity_inhalation_mists: str
    aspiration_hazard: str
    flammable_gases: str
    pyrophoric_liquids: str
    desensitized_explosives: str
    hazardous_to_the_aquatic_environment_acute: str
    hazardous_to_the_aquatic_environment_long_term: str
    aerosols: str
    pyrophoric_solids: str
    acute_toxicity_oral: str
    skin_corrosion_irritation: str
    hazardous_to_the_ozone_layer: str
    self_heating: str
    serious_eye_damage_irritation: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsSdsSection2GhsReproductiveToxicity(BaseModel):
    id: int
    sds_id: str
    text: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetSdsSdsSection2GhsToxicitySingleExposure(BaseModel):
    id: int
    sds_id: str
    text: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetSdsSdsSection2GhsToxicityRepeatedExposure(BaseModel):
    id: int
    sds_id: str
    text: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetSdsSdsProduct(BaseModel):
    id: int
    name: str
    sds_id: str
    sds_section2_label: GetSdsSdsSection2Label
    sds_section2_ghs: GetSdsSdsSection2Ghs
    sds_section2_ghs_reproductive_toxicities: List[
        GetSdsSdsSection2GhsReproductiveToxicity
    ]
    sds_section2_ghs_toxicity_single_exposures: List[
        GetSdsSdsSection2GhsToxicitySingleExposure
    ]
    sds_section2_ghs_toxicity_repeated_exposures: List[
        GetSdsSdsSection2GhsToxicityRepeatedExposure
    ]
    sds_section3_list: List[GetSdsSdsProductSection3]
    sds_section9_list: List[GetSdsSdsProductSection9]
    sds_section8_acgih_list: List[GetSdsSection8ACGIH]
    sds_section8_dnel_dmel_list: List[GetSdsSection8DNELDMEL]
    sds_section8_jsoh_list: List[GetSdsSection8JSOH]
    sds_section1_importers: List[GetSdsSdsProductSection1Importer]
    sds_section1_manufacturer: List[GetSdsSdsProductSection1Manufacturer]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetSdsSdsSection14(BaseModel):
    id: int
    sds_id: str
    un_number: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetSdsSds(BaseModel):
    id: int
    uuid: str
    name: str
    note: str
    status_id: int
    timestamp: int
    updated_by: str
    company_id: str
    published_at: Optional[datetime]
    revised_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]
    sds_section8_list: List[GetSdsSection8]
    sds_section14: GetSdsSdsSection14
    sds_products: List[GetSdsSdsProduct]


class GetSds(BaseModel):
    sds: GetSdsSds


@router.get("", response_model=GetSdses)
def get_sdses(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = Query(None),
    page: Optional[int] = Query(None),
    keywordList: List[str] = Query(default=[]),
    status_id_list: Optional[List[int]] = Query(None),
    show_deleted_sds: bool = Query(default=False),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        if limit is None:
            limit = 15
        if page is None:
            page = 0
        if status_id_list is None:
            status_id_list = status_id_list = StatusId.to_list()
        if current_user.role_id == RoleId.ASSISTANT:
            limit = 15
            page = 0

        keywordList = [re.escape(k.lower()) for k in keywordList]
        query = generateRegexQuery(keywordList)

        sdses = crud.sds.get_sdses(
            db=db,
            skip=page * limit,
            limit=limit,
            status_id_list=status_id_list,
            query=query,
            show_deleted_sds=show_deleted_sds,
        )

        total = crud.sds.count_sdses(
            db=db,
            status_id_list=status_id_list,
            query=query,
            show_deleted_sds=show_deleted_sds,
        )

        res = jsonable_encoder({"sdses": sdses, "total": total,})
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.get("/expired")
def get_expired_sdses(*, db: Session = Depends(deps.get_db),) -> None:
    try:
        sdses = crud.sds.get_expired_sdses(db)
        for_range = (len(sdses) // LIMIT) + 1
        for i in range(for_range):
            text = "以下のSDSが分析完了期限を過ぎています\n"
            for sds in sdses[i * LIMIT : i * LIMIT + LIMIT]:
                text += f"【企業名】{sds.company.name}【PDF名】{sds.name}【ステータス】{StatusId(sds.status_id).to_admin_string()}{'【一次入力者】'+sds.assistant_logs[0].user.first_name if len(sds.assistant_logs)> 0 else ''}{'【二次入力者】'+sds.assistant_log_cross_checks[0].user.first_name if len(sds.assistant_log_cross_checks)> 0 else ''}\n"  # noqa
            sendSlackNotification(
                url=settings.SLACK_WEBHOOK_URL_LOG, text=text,  # noqa
            )

    except Exception as e:
        print(e)
        print(traceback.format_exc())
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.get("/{sds_uuid}", response_model=GetSds)
def get_sds(
    *,
    db: Session = Depends(deps.get_db),
    sds_uuid: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        sds = crud.sds.get_sds(db=db, uuid=sds_uuid)
        if sds is None:
            raise HTTPException(
                status_code=400, detail="Bad Request",
            )

        res = jsonable_encoder({"sds": sds,})
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.put("/{sds_uuid}/assistant/log/start", response_model=UpdateAdminSdsStartWork)
def update_admin_sds_assistant_log(
    *,
    db: Session = Depends(deps.get_db),
    sds_uuid: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(db=db, uuid=sds_uuid)
        if prev_sds is None:
            raise HTTPException(
                status_code=400, detail="Bad Request",
            )

        # 複数人へのアサインはできないようにする
        if len(prev_sds.assistant_logs) > 0:
            raise HTTPException(
                status_code=400, detail="Bad Request",
            )

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = SdsUpdate(
            uuid=str(prev_sds.uuid),
            company_id=str(prev_sds.company_id),
            deleted_at=prev_sds.deleted_at,
            name=prev_sds.name,
            timestamp=prev_sds.timestamp,
            updated_by=prev_sds.updated_by,
            published_at=prev_sds.published_at,
            revised_at=prev_sds.revised_at,
            status_id=StatusId.ASSISTANT_CHECKING,
            note=prev_sds.note,
            sds_products=[
                SdsProductUpdate(
                    sds_id=product.sds_id,
                    name=product.name,
                    deleted_at=product.deleted_at,
                    sds_section1_importers=[
                        SdsSection1ImporterUpdate(
                            sds_id=importer.sds_id,
                            sds_product_id=importer.sds_product_id,
                            name=importer.name,
                            address=importer.address,
                            phone=importer.phone,
                            deleted_at=importer.deleted_at,
                        )
                        for importer in product.sds_section1_importers
                    ],
                    sds_section1_manufacturers=[
                        SdsSection1ManufacturerUpdate(
                            sds_id=manufacturer.sds_id,
                            sds_product_id=manufacturer.sds_product_id,
                            name=manufacturer.name,
                            address=manufacturer.address,
                            phone=manufacturer.phone,
                            deleted_at=manufacturer.deleted_at,
                        )
                        for manufacturer in product.sds_section1_manufacturers
                    ],
                    sds_section2_ghs=SdsSection2GhsUpdate(
                        sds_id=product.sds_section2_ghs.sds_id,
                        sds_product_id=0,
                        explosives=product.sds_section2_ghs.explosives,
                        flammable_gases=product.sds_section2_ghs.flammable_gases,
                        aerosols=product.sds_section2_ghs.aerosols,
                        oxidizing_gases=product.sds_section2_ghs.oxidizing_gases,
                        gases_under_pressure=product.sds_section2_ghs.gases_under_pressure,
                        flammable_liquids=product.sds_section2_ghs.flammable_liquids,
                        flammable_solids=product.sds_section2_ghs.flammable_solids,
                        self_reactive=product.sds_section2_ghs.self_reactive,
                        pyrophoric_liquids=product.sds_section2_ghs.pyrophoric_liquids,
                        pyrophoric_solids=product.sds_section2_ghs.pyrophoric_solids,
                        self_heating=product.sds_section2_ghs.self_heating,
                        substances_and_mixtures=product.sds_section2_ghs.substances_and_mixtures,
                        oxidizing_liquids=product.sds_section2_ghs.oxidizing_liquids,
                        oxidizing_solids=product.sds_section2_ghs.oxidizing_solids,
                        organic_peroxides=product.sds_section2_ghs.organic_peroxides,
                        corrosive_to_metals=product.sds_section2_ghs.corrosive_to_metals,
                        desensitized_explosives=product.sds_section2_ghs.desensitized_explosives,
                        acute_toxicity_oral=product.sds_section2_ghs.acute_toxicity_oral,
                        acute_toxicity_dermal=product.sds_section2_ghs.acute_toxicity_dermal,
                        acute_toxicity_inhalation_gases=product.sds_section2_ghs.acute_toxicity_inhalation_gases,
                        acute_toxicity_inhalation_vapours=product.sds_section2_ghs.acute_toxicity_inhalation_vapours,
                        acute_toxicity_inhalation_dusts=product.sds_section2_ghs.acute_toxicity_inhalation_dusts,
                        acute_toxicity_inhalation_mists=product.sds_section2_ghs.acute_toxicity_inhalation_mists,
                        skin_corrosion_irritation=product.sds_section2_ghs.skin_corrosion_irritation,
                        serious_eye_damage_irritation=product.sds_section2_ghs.serious_eye_damage_irritation,
                        respiratory_sensitization=product.sds_section2_ghs.respiratory_sensitization,
                        skin_sensitization=product.sds_section2_ghs.skin_sensitization,
                        germ_cell_mutagenicity=product.sds_section2_ghs.germ_cell_mutagenicity,
                        carcinogenicity=product.sds_section2_ghs.carcinogenicity,
                        aspiration_hazard=product.sds_section2_ghs.aspiration_hazard,
                        hazardous_to_the_aquatic_environment_acute=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,  # noqa
                        hazardous_to_the_aquatic_environment_long_term=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,  # noqa
                        hazardous_to_the_ozone_layer=product.sds_section2_ghs.hazardous_to_the_ozone_layer,
                    ),
                    sds_section2_label=SdsSection2LabelUpdate(
                        sds_id=product.sds_id,
                        sds_product_id=0,
                        bomb=product.sds_section2_label.bomb,
                        fire=product.sds_section2_label.fire,
                        fire_circle=product.sds_section2_label.fire_circle,
                        gas=product.sds_section2_label.gas,
                        toxic=product.sds_section2_label.toxic,
                        corrosion=product.sds_section2_label.corrosion,
                        exclamation=product.sds_section2_label.exclamation,
                        health=product.sds_section2_label.health,
                        environment=product.sds_section2_label.environment,
                        signal_words=product.sds_section2_label.signal_words,
                    ),
                    sds_section2_ghs_reproductive_toxicities=[
                        SdsSection2GhsReproductiveToxicityUpdate(
                            sds_id=rt.sds_id, text=rt.text, deleted_at=rt.deleted_at,
                        )
                        for rt in product.sds_section2_ghs_reproductive_toxicities
                    ],
                    sds_section2_ghs_toxicity_single_exposures=[
                        SdsSection2GhsToxicitySingleExposureUpdate(
                            sds_id=tse.sds_id, text=tse.text, deleted_at=tse.deleted_at,
                        )
                        for tse in product.sds_section2_ghs_toxicity_single_exposures
                    ],
                    sds_section2_ghs_toxicity_repeated_exposures=[
                        SdsSection2GhsToxicityRepeatedExposureUpdate(
                            sds_id=tre.sds_id, text=tre.text, deleted_at=tre.deleted_at,
                        )
                        for tre in product.sds_section2_ghs_toxicity_repeated_exposures
                    ],
                    sds_section3_list=[
                        SdsSection3Update(
                            material_name=section3.material_name,
                            concentration=section3.concentration,
                            encs_number=section3.encs_number,
                            ishl_number=section3.ishl_number,
                            deleted_at=section3.deleted_at,
                            sds_section3_cas_list=[
                                SdsSection3CasUpdate(
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
                                )
                                for cas in section3.sds_section3_cas_list
                            ],
                        )
                        for section3 in product.sds_section3_list
                    ],
                    sds_section8_jsoh_list=[
                        SdsSection8JSOHUpdate(
                            category_concentration=section8.category_concentration,
                            category_dust=section8.category_dust,
                            category_dust_respirable=section8.category_dust_respirable,
                            ppm=section8.ppm,
                            amount=section8.amount,
                            other=section8.other,
                            material_list=[
                                SdsSection8JSOHMaterialUpdate(
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8JSOHCasUpdate(
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in product.sds_section8_jsoh_list
                    ],
                    sds_section8_dnel_dmel_list=[
                        SdsSection8DNELDMELUpdate(
                            category_user=section8.category_user,
                            category_term=section8.category_term,
                            category_dust_route=section8.category_dust_route,
                            category_measurement=section8.category_measurement,
                            ppm=section8.ppm,
                            amount=section8.amount,
                            other=section8.other,
                            material_list=[
                                SdsSection8DNELDMELMaterialUpdate(
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8DNELDMELCasUpdate(
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in product.sds_section8_dnel_dmel_list
                    ],
                    sds_section8_acgih_list=[
                        SdsSection8ACGIHUpdate(
                            category=section8.category,
                            ppm=section8.ppm,
                            amount=section8.amount,
                            other=section8.other,
                            material_list=[
                                SdsSection8ACGIHMaterialUpdate(
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8ACGIHCasUpdate(
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in product.sds_section8_acgih_list
                    ],
                    sds_section9_list=[
                        SdsSection9Update(
                            sds_id=section9.sds_id,
                            sds_product_id=section9.sds_product_id,
                            condition=section9.condition,
                            flash_point=section9.flash_point,
                            physical_condition=section9.physical_condition,
                            form=section9.form,
                            measurement_method=section9.measurement_method,
                            deleted_at=section9.deleted_at,
                        )
                        for section9 in product.sds_section9_list
                    ],
                )
                for product in prev_sds.sds_products
            ],
            sds_section8_list=[
                SdsSection8Update(skin_protection=section8.skin_protection,)
                for section8 in prev_sds.sds_section8_list
            ],
            sds_section14=SdsSection14Update(
                sds_id=prev_sds.sds_section14.sds_id,
                un_number=prev_sds.sds_section14.un_number,
                deleted_at=prev_sds.sds_section14.deleted_at,
            ),
        )
        next_sds = crud.sds.update(db=db, db_obj=prev_sds, obj_in=obj_in)

        obj_in_assistant_log = AssistantLogCreate(
            id=None,
            user_id=current_user.uuid,
            sds_id=sds_uuid,
            started_at=datetime.now(),
            ended_at=None,
            deleted_at=None,
        )
        assistant_log = crud.assistant_log.create(db=db, obj_in=obj_in_assistant_log)

        res = jsonable_encoder({"sds": next_sds, "assistant_log": assistant_log,})
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        print(traceback.format_exc())
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.put(
    "/{sds_uuid}/assistant/log/crosscheck/start", response_model=UpdateAdminSdsStartWork
)
def update_admin_sds_assistant_log_crosscheck(
    *,
    db: Session = Depends(deps.get_db),
    sds_uuid: str = "",
    current_user: User = Depends(deps.is_supervisor_and_more),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(db=db, uuid=sds_uuid)
        if prev_sds is None:
            raise HTTPException(
                status_code=400, detail="Bad Request",
            )

        # 複数人へのアサインはできないようにする
        if len(prev_sds.assistant_log_cross_checks) > 0:
            raise HTTPException(
                status_code=400, detail="Bad Request",
            )

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = SdsUpdate(
            uuid=str(prev_sds.uuid),
            company_id=str(prev_sds.company_id),
            deleted_at=prev_sds.deleted_at,
            name=prev_sds.name,
            timestamp=prev_sds.timestamp,
            updated_by=prev_sds.updated_by,
            published_at=prev_sds.published_at,
            revised_at=prev_sds.revised_at,
            status_id=StatusId.CROSSCHECKING,
            note=prev_sds.note,
            sds_products=[
                SdsProductUpdate(
                    sds_id=product.sds_id,
                    name=product.name,
                    deleted_at=product.deleted_at,
                    sds_section1_importers=[
                        SdsSection1ImporterUpdate(
                            sds_id=importer.sds_id,
                            sds_product_id=importer.sds_product_id,
                            name=importer.name,
                            address=importer.address,
                            phone=importer.phone,
                            deleted_at=importer.deleted_at,
                        )
                        for importer in product.sds_section1_importers
                    ],
                    sds_section1_manufacturers=[
                        SdsSection1ManufacturerUpdate(
                            sds_id=manufacturer.sds_id,
                            sds_product_id=manufacturer.sds_product_id,
                            name=manufacturer.name,
                            address=manufacturer.address,
                            phone=manufacturer.phone,
                            deleted_at=manufacturer.deleted_at,
                        )
                        for manufacturer in product.sds_section1_manufacturers
                    ],
                    sds_section2_ghs=SdsSection2GhsUpdate(
                        sds_id=product.sds_section2_ghs.sds_id,
                        sds_product_id=0,
                        deleted_at=product.sds_section2_ghs.deleted_at,
                        explosives=product.sds_section2_ghs.explosives,
                        flammable_gases=product.sds_section2_ghs.flammable_gases,
                        aerosols=product.sds_section2_ghs.aerosols,
                        oxidizing_gases=product.sds_section2_ghs.oxidizing_gases,
                        gases_under_pressure=product.sds_section2_ghs.gases_under_pressure,
                        flammable_liquids=product.sds_section2_ghs.flammable_liquids,
                        flammable_solids=product.sds_section2_ghs.flammable_solids,
                        self_reactive=product.sds_section2_ghs.self_reactive,
                        pyrophoric_liquids=product.sds_section2_ghs.pyrophoric_liquids,
                        pyrophoric_solids=product.sds_section2_ghs.pyrophoric_solids,
                        self_heating=product.sds_section2_ghs.self_heating,
                        substances_and_mixtures=product.sds_section2_ghs.substances_and_mixtures,
                        oxidizing_liquids=product.sds_section2_ghs.oxidizing_liquids,
                        oxidizing_solids=product.sds_section2_ghs.oxidizing_solids,
                        organic_peroxides=product.sds_section2_ghs.organic_peroxides,
                        corrosive_to_metals=product.sds_section2_ghs.corrosive_to_metals,
                        desensitized_explosives=product.sds_section2_ghs.desensitized_explosives,
                        acute_toxicity_oral=product.sds_section2_ghs.acute_toxicity_oral,
                        acute_toxicity_dermal=product.sds_section2_ghs.acute_toxicity_dermal,
                        acute_toxicity_inhalation_gases=product.sds_section2_ghs.acute_toxicity_inhalation_gases,
                        acute_toxicity_inhalation_vapours=product.sds_section2_ghs.acute_toxicity_inhalation_vapours,
                        acute_toxicity_inhalation_dusts=product.sds_section2_ghs.acute_toxicity_inhalation_dusts,
                        acute_toxicity_inhalation_mists=product.sds_section2_ghs.acute_toxicity_inhalation_mists,
                        skin_corrosion_irritation=product.sds_section2_ghs.skin_corrosion_irritation,
                        serious_eye_damage_irritation=product.sds_section2_ghs.serious_eye_damage_irritation,
                        respiratory_sensitization=product.sds_section2_ghs.respiratory_sensitization,
                        skin_sensitization=product.sds_section2_ghs.skin_sensitization,
                        germ_cell_mutagenicity=product.sds_section2_ghs.germ_cell_mutagenicity,
                        carcinogenicity=product.sds_section2_ghs.carcinogenicity,
                        aspiration_hazard=product.sds_section2_ghs.aspiration_hazard,
                        hazardous_to_the_aquatic_environment_acute=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,  # noqa
                        hazardous_to_the_aquatic_environment_long_term=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,  # noqa
                        hazardous_to_the_ozone_layer=product.sds_section2_ghs.hazardous_to_the_ozone_layer,
                    ),
                    sds_section2_label=SdsSection2LabelUpdate(
                        sds_id=product.sds_section2_label.sds_id,
                        sds_product_id=0,
                        bomb=product.sds_section2_label.bomb,
                        fire=product.sds_section2_label.fire,
                        fire_circle=product.sds_section2_label.fire_circle,
                        gas=product.sds_section2_label.gas,
                        toxic=product.sds_section2_label.toxic,
                        corrosion=product.sds_section2_label.corrosion,
                        exclamation=product.sds_section2_label.exclamation,
                        health=product.sds_section2_label.health,
                        environment=product.sds_section2_label.environment,
                        signal_words=product.sds_section2_label.signal_words,
                    ),
                    sds_section2_ghs_reproductive_toxicities=[
                        SdsSection2GhsReproductiveToxicityUpdate(
                            sds_id=rt.sds_id, text=rt.text, deleted_at=rt.deleted_at,
                        )
                        for rt in product.sds_section2_ghs_reproductive_toxicities
                    ],
                    sds_section2_ghs_toxicity_single_exposures=[
                        SdsSection2GhsToxicitySingleExposureUpdate(
                            sds_id=tse.sds_id, text=tse.text, deleted_at=tse.deleted_at,
                        )
                        for tse in product.sds_section2_ghs_toxicity_single_exposures
                    ],
                    sds_section2_ghs_toxicity_repeated_exposures=[
                        SdsSection2GhsToxicityRepeatedExposureUpdate(
                            sds_id=tre.sds_id, text=tre.text, deleted_at=tre.deleted_at,
                        )
                        for tre in product.sds_section2_ghs_toxicity_repeated_exposures
                    ],
                    sds_section3_list=[
                        SdsSection3Update(
                            material_name=section3.material_name,
                            concentration=section3.concentration,
                            encs_number=section3.encs_number,
                            ishl_number=section3.ishl_number,
                            deleted_at=section3.deleted_at,
                            sds_section3_cas_list=[
                                SdsSection3CasUpdate(
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
                                )
                                for cas in section3.sds_section3_cas_list
                            ],
                        )
                        for section3 in product.sds_section3_list
                    ],
                    sds_section8_jsoh_list=[
                        SdsSection8JSOHUpdate(
                            category_concentration=section8.category_concentration,
                            category_dust=section8.category_dust,
                            category_dust_respirable=section8.category_dust_respirable,
                            ppm=section8.ppm,
                            amount=section8.amount,
                            other=section8.other,
                            material_list=[
                                SdsSection8JSOHMaterialUpdate(
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8JSOHCasUpdate(
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in product.sds_section8_jsoh_list
                    ],
                    sds_section8_dnel_dmel_list=[
                        SdsSection8DNELDMELUpdate(
                            category_user=section8.category_user,
                            category_term=section8.category_term,
                            category_dust_route=section8.category_dust_route,
                            category_measurement=section8.category_measurement,
                            ppm=section8.ppm,
                            amount=section8.amount,
                            other=section8.other,
                            material_list=[
                                SdsSection8DNELDMELMaterialUpdate(
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8DNELDMELCasUpdate(
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in product.sds_section8_dnel_dmel_list
                    ],
                    sds_section8_acgih_list=[
                        SdsSection8ACGIHUpdate(
                            category=section8.category,
                            ppm=section8.ppm,
                            amount=section8.amount,
                            other=section8.other,
                            material_list=[
                                SdsSection8ACGIHMaterialUpdate(
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8ACGIHCasUpdate(
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in product.sds_section8_acgih_list
                    ],
                    sds_section9_list=[
                        SdsSection9Update(
                            sds_id=section9.sds_id,
                            sds_product_id=section9.sds_product_id,
                            condition=section9.condition,
                            flash_point=section9.flash_point,
                            physical_condition=section9.physical_condition,
                            form=section9.form,
                            measurement_method=section9.measurement_method,
                            deleted_at=section9.deleted_at,
                        )
                        for section9 in product.sds_section9_list
                    ],
                )
                for product in prev_sds.sds_products
            ],
            sds_section8_list=[
                SdsSection8Update(skin_protection=section8.skin_protection,)
                for section8 in prev_sds.sds_section8_list
            ],
            sds_section14=SdsSection14Update(
                sds_id=prev_sds.sds_section14.sds_id,
                un_number=prev_sds.sds_section14.un_number,
                deleted_at=prev_sds.sds_section14.deleted_at,
            ),
        )
        next_sds = crud.sds.update(db=db, db_obj=prev_sds, obj_in=obj_in)

        obj_in_assistant_log_cross_check = AssistantLogCrossCheckCreate(
            id=None,
            user_id=current_user.uuid,
            sds_id=sds_uuid,
            started_at=datetime.now(),
            ended_at=None,
            deleted_at=None,
        )
        assistant_log_cross_check = crud.assistant_log_cross_check.create(
            db=db, obj_in=obj_in_assistant_log_cross_check
        )

        res = jsonable_encoder(
            {"sds": next_sds, "assistant_log_cross_check": assistant_log_cross_check,}
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        print(traceback.format_exc())
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.put("/{sds_id}", response_model=UpdateSds)
async def update_sds(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    note: str = Body(default=""),
    status_id: str = Body(default=""),
    published_at: str = Body(default=None),
    revised_at: str = Body(default=None),
    un_number: str = Body(default=""),
    sds_section8_list: List[str] = Body(default=[]),
    products: List[SdsUpdateBodyProduct] = Body(default=[]),
    supervisor: User = Depends(deps.is_assistant_and_more),
) -> Any:
    """
    Args: company_id(str): companyテーブルのuuid。
    Form: sds_list(list[UploadFile]): スキャンするファイルのデータ

    Returns: None

    Note:
        スキャンする前に、現在アップロードしているSDSの枚数をカウントして、上限に達していたらエラーを返す。フロントでも制御する予定
        Cloud Storageに読み取るSDSをアップロードする
        Cloud Functionsでスキャン処理をする
    """
    try:
        prev_sds = crud.sds.get_sds(db=db, uuid=sds_id)
        if prev_sds is None:
            raise HTTPException(
                status_code=400, detail="Bad Request",
            )
        # ユーザーが編集中または完了にした場合は編集できなくする
        if prev_sds.status_id >= StatusId.PROCESSED:
            raise HTTPException(
                status_code=400, detail="Bad Request",
            )

        # Admin以外はステータス変更をできなくする
        if supervisor.role_id <= RoleId.SUPERVISOR:
            status_id = prev_sds.status_id

        # DBに保存
        obj_in = SdsUpdate(
            uuid=prev_sds.uuid,
            company_id=prev_sds.company_id,
            deleted_at=None,
            name=prev_sds.name,
            timestamp=prev_sds.timestamp,
            updated_by=prev_sds.updated_by,
            published_at=published_at,
            revised_at=revised_at,
            status_id=status_id,
            note=note,
            sds_products=[
                SdsProductUpdate(
                    name=p.name,
                    sds_id=sds_id,
                    deleted_at=None,
                    sds_section3_list=[
                        SdsSection3Update(
                            material_name=sec3.material_name,
                            concentration=sec3.concentration,
                            encs_number=sec3.encs_number,
                            ishl_number=sec3.ishl_number,
                            deleted_at=None,
                            sds_section3_cas_list=[
                                SdsSection3CasUpdate(
                                    cas_number=cas.cas_number, deleted_at=None,
                                )
                                for cas in sec3.sds_section3_cas_list
                            ],
                        )
                        for sec3 in p.sds_section3_list
                    ],
                    sds_section1_importers=[
                        SdsSection1ImporterUpdate(
                            sds_id=sds_id,
                            sds_product_id=0,
                            name=importer.name,
                            address=importer.address,
                            phone=importer.phone,
                        )
                        for importer in p.importers
                    ],
                    sds_section1_manufacturers=[
                        SdsSection1ManufacturerUpdate(
                            sds_id=sds_id,
                            sds_product_id=0,
                            name=manufacturer.name,
                            address=manufacturer.address,
                            phone=manufacturer.phone,
                        )
                        for manufacturer in p.manufacturers
                    ],
                    sds_section2_ghs=SdsSection2GhsUpdate(
                        sds_id=sds_id,
                        sds_product_id=0,
                        deleted_at=None,
                        explosives=p.sds_section2_ghs.explosives,
                        flammable_gases=p.sds_section2_ghs.flammable_gases,
                        aerosols=p.sds_section2_ghs.aerosols,
                        oxidizing_gases=p.sds_section2_ghs.oxidizing_gases,
                        gases_under_pressure=p.sds_section2_ghs.gases_under_pressure,
                        flammable_liquids=p.sds_section2_ghs.flammable_liquids,
                        flammable_solids=p.sds_section2_ghs.flammable_solids,
                        self_reactive=p.sds_section2_ghs.self_reactive,
                        pyrophoric_liquids=p.sds_section2_ghs.pyrophoric_liquids,
                        pyrophoric_solids=p.sds_section2_ghs.pyrophoric_solids,
                        self_heating=p.sds_section2_ghs.self_heating,
                        substances_and_mixtures=p.sds_section2_ghs.substances_and_mixtures,
                        oxidizing_liquids=p.sds_section2_ghs.oxidizing_liquids,
                        oxidizing_solids=p.sds_section2_ghs.oxidizing_solids,
                        organic_peroxides=p.sds_section2_ghs.organic_peroxides,
                        corrosive_to_metals=p.sds_section2_ghs.corrosive_to_metals,
                        desensitized_explosives=p.sds_section2_ghs.desensitized_explosives,
                        acute_toxicity_oral=p.sds_section2_ghs.acute_toxicity_oral,
                        acute_toxicity_dermal=p.sds_section2_ghs.acute_toxicity_dermal,
                        acute_toxicity_inhalation_gases=p.sds_section2_ghs.acute_toxicity_inhalation_gases,
                        acute_toxicity_inhalation_vapours=p.sds_section2_ghs.acute_toxicity_inhalation_vapours,
                        acute_toxicity_inhalation_dusts=p.sds_section2_ghs.acute_toxicity_inhalation_dusts,
                        acute_toxicity_inhalation_mists=p.sds_section2_ghs.acute_toxicity_inhalation_mists,
                        skin_corrosion_irritation=p.sds_section2_ghs.skin_corrosion_irritation,
                        serious_eye_damage_irritation=p.sds_section2_ghs.serious_eye_damage_irritation,
                        respiratory_sensitization=p.sds_section2_ghs.respiratory_sensitization,
                        skin_sensitization=p.sds_section2_ghs.skin_sensitization,
                        germ_cell_mutagenicity=p.sds_section2_ghs.germ_cell_mutagenicity,
                        carcinogenicity=p.sds_section2_ghs.carcinogenicity,
                        aspiration_hazard=p.sds_section2_ghs.aspiration_hazard,
                        hazardous_to_the_aquatic_environment_acute=p.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,
                        hazardous_to_the_aquatic_environment_long_term=p.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,
                        hazardous_to_the_ozone_layer=p.sds_section2_ghs.hazardous_to_the_ozone_layer,
                    ),
                    sds_section2_label=SdsSection2LabelUpdate(
                        sds_id=prev_sds.uuid,
                        sds_product_id=0,
                        bomb=p.sds_section2_label.bomb,
                        fire=p.sds_section2_label.fire,
                        fire_circle=p.sds_section2_label.fire_circle,
                        gas=p.sds_section2_label.gas,
                        corrosion=p.sds_section2_label.corrosion,
                        toxic=p.sds_section2_label.toxic,
                        exclamation=p.sds_section2_label.exclamation,
                        health=p.sds_section2_label.health,
                        environment=p.sds_section2_label.environment,
                        signal_words=p.sds_section2_label.signal_words,
                        deleted_at=None,
                    ),
                    sds_section2_ghs_reproductive_toxicities=[
                        SdsSection2GhsReproductiveToxicityUpdate(
                            text=t.text, sds_id=sds_id
                        )
                        for t in p.sds_section2_ghs_reproductive_toxicities
                    ],
                    sds_section2_ghs_toxicity_single_exposures=[
                        SdsSection2GhsToxicitySingleExposureUpdate(
                            text=t.text, sds_id=sds_id
                        )
                        for t in p.sds_section2_ghs_toxicity_single_exposures
                    ],
                    sds_section2_ghs_toxicity_repeated_exposures=[
                        SdsSection2GhsToxicityRepeatedExposureUpdate(
                            text=t.text, sds_id=sds_id
                        )
                        for t in p.sds_section2_ghs_toxicity_repeated_exposures
                    ],
                    sds_section8_jsoh_list=[
                        SdsSection8JSOHUpdate(
                            category_concentration=section8.category_concentration,
                            category_dust=section8.category_dust,
                            category_dust_respirable=section8.category_dust_respirable,
                            ppm=section8.ppm,
                            amount=section8.amount,
                            other=section8.other,
                            material_list=[
                                SdsSection8JSOHMaterialUpdate(
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8JSOHCasUpdate(
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in p.sds_section8_jsoh_list
                    ],
                    sds_section8_dnel_dmel_list=[
                        SdsSection8DNELDMELUpdate(
                            category_user=section8.category_user,
                            category_term=section8.category_term,
                            category_dust_route=section8.category_dust_route,
                            category_measurement=section8.category_measurement,
                            ppm=section8.ppm,
                            amount=section8.amount,
                            other=section8.other,
                            material_list=[
                                SdsSection8DNELDMELMaterialUpdate(
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8DNELDMELCasUpdate(
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in p.sds_section8_dnel_dmel_list
                    ],
                    sds_section8_acgih_list=[
                        SdsSection8ACGIHUpdate(
                            category=section8.category,
                            ppm=section8.ppm,
                            amount=section8.amount,
                            other=section8.other,
                            material_list=[
                                SdsSection8ACGIHMaterialUpdate(
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8ACGIHCasUpdate(
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in p.sds_section8_acgih_list
                    ],
                    sds_section9_list=[
                        SdsSection9Update(
                            sds_id=sds_id,
                            sds_product_id=0,
                            condition=section9.condition,
                            flash_point=section9.flash_point,
                            physical_condition=section9.physical_condition,
                            form=section9.form,
                            measurement_method=section9.measurement_method,
                        )
                        for section9 in p.sds_section9_list
                    ],
                )
                for p in products
            ],
            sds_section8_list=[
                SdsSection8Update(skin_protection=section8,)
                for section8 in sds_section8_list
            ],
            sds_section14=SdsSection14Update(
                sds_id=sds_id, un_number=un_number, deleted_at=None,
            ),
        )
        crud.sds.update(db=db, db_obj=prev_sds, obj_in=obj_in)

        return JSONResponse(content=jsonable_encoder({}))

    except Exception as e:
        print(e)
        print(traceback.format_exc())
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.put("/{sds_id}/status_id", response_model=UpdateSds)
async def update_sds_status_id(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    obj_in: SdsUpdateStatusId = None,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    """
    SDSのステータスを更新する
    """
    try:
        prev_sds = crud.sds.get_sds(db=db, uuid=sds_id)

        if prev_sds is None:
            raise HTTPException(
                status_code=400, detail="Bad Request",
            )

        # DBに保存
        crud.sds.update_sds_status_id(db=db, db_obj=prev_sds, obj_in=obj_in)

        return JSONResponse(content=jsonable_encoder({}))

    except Exception as e:
        print(e)
        print(traceback.format_exc())
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.post("/delete")
def delete_company_sdses(
    *,
    db: Session = Depends(deps.get_db),
    sds_uuid_list: list[str] = Form(default=[]),
    client_ip=Depends(deps.is_whitelist_ip),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    """
    Args:
        sds_uuid_list(list[str]): 削除するsdsデータのuuidのリスト
    Returns:
        None
    """
    try:
        sdses = crud.sds.get_sdses_by_uuid(db=db, uuid_list=sds_uuid_list,)
        # アルバイトの作業中のSDSが混ざってる場合は削除できないようにする
        for sds in sdses:
            if sds.status_id in [
                StatusId.ASSISTANT_CHECKING,
                StatusId.ASSISTANT_DONE,
                StatusId.CROSSCHECKING,
            ]:
                return JSONResponse(content="分析中のデータは削除できません", status_code=400)

        db.commit()
        sdses = crud.sds.updateDeletedAtBulk(
            db=db, uuid_list=sds_uuid_list, deleted_at=datetime.now(),
        )
        res = jsonable_encoder(sdses)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        return JSONResponse(content="処理中にエラーが発生しました。時間を置いて再度実行してください。", status_code=400)

