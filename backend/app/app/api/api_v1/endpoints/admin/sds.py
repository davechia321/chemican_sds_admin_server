import re
from datetime import datetime
from typing import Any, List, Optional

from app import crud, schemas
from app.api import deps
from app.constant.constant import LIMIT
from app.constant.enum import RoleId, StatusId
from app.core.config import settings
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.plugin.dateparser import parse_datetime_string
from app.plugin.slack import sendSlackNotification
from app.schemas.assistant_log import AssistantLogBase, AssistantLogCreate
from app.schemas.assistant_log_cross_check import AssistantLogCrossCheckCreate
from app.schemas.sds import SdsBase, SdsUpdateStatusId
from app.schemas.sds_type import SdsTypeBase
from fastapi import APIRouter, Body, Depends, Form, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


class GetSdsesSdsSdsProductSection3Cas(BaseModel):
    id: int
    cas_number: str
    sds_id: str
    sds_section3_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetSdsesSdsSdsProductSection3Material(BaseModel):
    id: int
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    sds_id: str
    sds_product_id: str
    concentration_inequarity_sign_min: str
    concentration_inequarity_sign_max: str
    concentration_unit: str
    concentration_min: Optional[float]
    concentration_max: Optional[float]
    cas_list: List[GetSdsesSdsSdsProductSection3Cas]


class GetSdsesSdsSdsProductSection3(BaseModel):
    id: int
    composition: str
    sds_id: str
    sds_product_id: str
    material_list: List[GetSdsesSdsSdsProductSection3Material]


class GetSdsesSdsSdsProductSection9BoilingPoint(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    boiling_point: str
    boiling_point_unit: str
    boiling_point_min: float
    boiling_point_max: float
    boiling_point_inequarity_sign_min: str
    boiling_point_inequarity_sign_max: str
    measurement_method: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    deleted_at: Optional[datetime]


class GetSdsesSdsSdsProductSection9FlashPoint(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    flash_point: str
    flash_point_unit: str
    flash_point_min: float
    flash_point_max: float
    flash_point_inequarity_sign_min: str
    flash_point_inequarity_sign_max: str
    measurement_method: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    deleted_at: Optional[datetime]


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


class GetSdsesSdsSdsProductSection15Cas(BaseModel):
    id: int
    sds_id: str
    sds_section15_material_id: int
    cas_number: str
    created_at: datetime
    updated_at: datetime
    deleted_at: datetime


class GetSdsesSdsSdsProductSection15Material(BaseModel):
    id: int
    sds_id: str
    sds_section15_id: int
    material_name: str
    cas_list: List[GetSdsesSdsSdsProductSection15Cas]
    created_at: datetime
    updated_at: datetime
    deleted_at: datetime


class GetSdsesSdsSdsProductSection15(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    law: str
    regulation1: str
    regulation2: str
    regulation3: str
    regulation4: str
    regulation5: str
    applicable: bool
    material_list: List[GetSdsesSdsSdsProductSection15Material]
    created_at: datetime
    updated_at: datetime
    deleted_at: datetime


class GetSdsesSdsSdsProduct(BaseModel):
    id: int
    name: str
    sds_id: str
    sds_section1_importers: List[GetSdsesSdsSdsProductSection1Importer]
    sds_section1_manufacturer: List[GetSdsesSdsSdsProductSection1Manufacturer]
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
    sds_section3: GetSdsesSdsSdsProductSection3
    sds_section9_list: List[GetSdsesSdsSdsProductSection9]
    sds_section9_flash_point_list: List[GetSdsesSdsSdsProductSection9FlashPoint]
    sds_section9_boiling_point_list: List[GetSdsesSdsSdsProductSection9BoilingPoint]
    sds_section15_list: List[GetSdsesSdsSdsProductSection15]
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
    replaced_name: str
    note: str
    admin_note: str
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
    id: int
    skin_protection: str
    deleted_at: Optional[str]


class SdsUpdateBodySection8ACGIHCas(BaseModel):
    id: int
    sds_section8_acgih_material_id: int
    cas_number: str
    deleted_at: Optional[str]


class SdsUpdateBodySection8ACGIHMaterial(BaseModel):
    id: int
    sds_section8_acgih_id: int
    material_name: str
    cas_list: List[SdsUpdateBodySection8ACGIHCas]
    deleted_at: Optional[str]


class SdsUpdateBodySection8ACGIH(BaseModel):
    id: int
    sds_product_id: int
    category: str
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsUpdateBodySection8ACGIHMaterial]
    deleted_at: Optional[str]


class SdsUpdateBodySection8DNELDMELCas(BaseModel):
    sds_section8_dnel_dmel_material_id: int
    cas_number: str
    deleted_at: Optional[str]


class SdsUpdateBodySection8DNELDMELMaterial(BaseModel):
    id: int
    sds_section8_dnel_dmel_id: int
    material_name: str
    cas_list: List[SdsUpdateBodySection8DNELDMELCas]
    deleted_at: Optional[str]


class SdsUpdateBodySection8DNELDMEL(BaseModel):
    id: int
    sds_product_id: int
    category_user: str
    category_term: str
    category_dust_route: str
    category_measurement: str
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsUpdateBodySection8DNELDMELMaterial]
    deleted_at: Optional[str]


class SdsUpdateBodySection8JSOHCas(BaseModel):
    sds_section8_jsoh_material_id: int
    cas_number: str
    deleted_at: Optional[str]


class SdsUpdateBodySection8JSOHMaterial(BaseModel):
    id: int
    sds_section8_jsoh_id: int
    material_name: str
    cas_list: List[SdsUpdateBodySection8JSOHCas]
    deleted_at: Optional[str]


class SdsUpdateBodySection8JSOH(BaseModel):
    id: int
    sds_product_id: int
    category_concentration: str
    category_dust: str
    category_dust_respirable: str
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[SdsUpdateBodySection8JSOHMaterial]
    deleted_at: Optional[str]


class SdsUpdateBodySection15Cas(BaseModel):
    sds_section15_material_id: int
    cas_number: str
    deleted_at: Optional[str]


class SdsUpdateBodySection15Material(BaseModel):
    id: int
    sds_section15_id: int
    material_name: str
    cas_list: List[SdsUpdateBodySection15Cas]
    deleted_at: Optional[str]


class SdsUpdateBodySection15(BaseModel):
    id: int
    sds_product_id: int
    law: str
    regulation1: str
    regulation2: str
    regulation3: str
    regulation4: str
    regulation5: str
    applicable: bool
    material_list: List[SdsUpdateBodySection15Material]
    deleted_at: Optional[str]


class SdsSection15Update(SdsUpdateBodySection15):
    pass


class SdsSection15MaterialUpdate(SdsUpdateBodySection15Material):
    pass


class SdsSection15CasUpdate(SdsUpdateBodySection15Cas):
    pass


class GetSdsSection15(SdsUpdateBodySection15):
    pass


class SdsUpdateBodySection3Cas(BaseModel):
    sds_section3_material_id: int
    cas_number: str
    deleted_at: Optional[str]


class SdsUpdateBodySection3Material(BaseModel):
    id: int
    sds_section3_id: int
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    concentration_inequarity_sign_min: str
    concentration_inequarity_sign_max: str
    concentration_unit: str
    concentration_min: Optional[float]
    concentration_max: Optional[float]
    cas_list: List[SdsUpdateBodySection3Cas]
    deleted_at: Optional[str]


class SdsUpdateBodySection3(BaseModel):
    id: int
    sds_product_id: int
    composition: str
    material_list: List[SdsUpdateBodySection3Material]
    deleted_at: Optional[str]


class SdsUpdateBodySection9BoilingPoint(BaseModel):
    id: int
    sds_product_id: int
    boiling_point: str
    boiling_point_unit: str
    boiling_point_min: float
    boiling_point_max: float
    boiling_point_inequarity_sign_min: str
    boiling_point_inequarity_sign_max: str
    measurement_method: str
    deleted_at: Optional[datetime]


class SdsUpdateBodySection9FlashPoint(BaseModel):
    id: int
    sds_product_id: int
    flash_point: str
    flash_point_unit: str
    flash_point_min: float
    flash_point_max: float
    flash_point_inequarity_sign_min: str
    flash_point_inequarity_sign_max: str
    measurement_method: str
    deleted_at: Optional[datetime]


class SdsUpdateBodySection9(BaseModel):
    id: int
    sds_product_id: int
    condition: str
    flash_point: str
    physical_condition: str
    form: str
    measurement_method: str
    deleted_at: Optional[str]


class SdsUpdateBodyImporter(BaseModel):
    id: int
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    deleted_at: Optional[str]


class SdsUpdateBodyManufacturer(BaseModel):
    id: int
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    deleted_at: Optional[str]


class SdsUpdateBodySection2Label(BaseModel):
    id: int
    sds_product_id: int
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
    deleted_at: Optional[str]


class SdsUpdateBodySection2Ghs(BaseModel):
    id: int
    sds_product_id: int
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
    deleted_at: Optional[str]


class SdsUpdateBodySection2ReproductiveToxicity(BaseModel):
    id: int
    sds_product_id: int
    text: str
    deleted_at: Optional[str]


class SdsUpdateBodySection2ToxicitySingleExposure(BaseModel):
    id: int
    sds_product_id: int
    text: str
    deleted_at: Optional[str]


class SdsUpdateBodySection2ToxicityRepeatedExposure(BaseModel):
    id: int
    sds_product_id: int
    text: str
    deleted_at: Optional[str]


class UpdateSdsSdsProductSection9BoilingPoint(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    boiling_point: str
    boiling_point_unit: str
    boiling_point_min: float
    boiling_point_max: float
    boiling_point_inequarity_sign_min: str
    boiling_point_inequarity_sign_max: str
    measurement_method: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    deleted_at: Optional[datetime]


class UpdateSdsSdsProductSection9FlashPoint(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    flash_point: str
    flash_point_unit: str
    flash_point_min: float
    flash_point_max: float
    flash_point_inequarity_sign_min: str
    flash_point_inequarity_sign_max: str
    measurement_method: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    deleted_at: Optional[datetime]


class SdsUpdateBodyProduct(BaseModel):
    id: int
    name: str
    sds_section1_importers: List[SdsUpdateBodyImporter]
    sds_section1_manufacturers: List[SdsUpdateBodyManufacturer]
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
    sds_section3: SdsUpdateBodySection3
    sds_section8_acgih_list: List[SdsUpdateBodySection8ACGIH]
    sds_section8_dnel_dmel_list: List[SdsUpdateBodySection8DNELDMEL]
    sds_section8_jsoh_list: List[SdsUpdateBodySection8JSOH]
    sds_section9_list: List[SdsUpdateBodySection9]
    sds_section9_flash_point_list: List[SdsUpdateBodySection9FlashPoint]
    sds_section9_boiling_point_list: List[SdsUpdateBodySection9BoilingPoint]
    sds_section15_list: List[SdsUpdateBodySection15]
    deleted_at: Optional[str]


class SdsUpdateBodySection14(BaseModel):
    id: int
    un_number: str


class UpdateSdsSdsProductSection3Cas(BaseModel):
    id: int
    cas_number: str
    sds_id: str
    sds_section3_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class UpdateSdsSdsProductSection3Material(BaseModel):
    id: int
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    sds_id: str
    sds_product_id: str
    concentration_inequarity_sign_min: str
    concentration_inequarity_sign_max: str
    concentration_unit: str
    concentration_min: Optional[float]
    concentration_max: Optional[float]
    cas_list: List[UpdateSdsSdsProductSection3Cas]


class UpdateSdsSdsProductSection3(BaseModel):
    id: int
    composition: str
    sds_id: str
    sds_product_id: str
    material_list: List[UpdateSdsSdsProductSection3Material]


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
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_name: str
    cas_number: str


class UpdateSdsSection8DNELDMEL(BaseModel):
    category_user: str
    category_term: str
    category_dust_route: str
    category_measurement: str
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_name: str
    cas_number: str


class UpdateSdsSection8JSOH(BaseModel):
    category_concentration: str
    category_dust: str
    category_dust_respirable: str
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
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
    sds_product_id: int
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
    deleted_at: Optional[str]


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
    sds_section3: UpdateSdsSdsProductSection3
    sds_section9_list: List[UpdateSdsSdsProductSection9]
    sds_section8_acgih_list: List[UpdateSdsSection8ACGIH]
    sds_section8_dnel_dmel_list: List[UpdateSdsSection8DNELDMEL]
    sds_section8_jsoh_list: List[UpdateSdsSection8JSOH]
    sds_section15_list: List[SdsUpdateBodySection15]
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
    replaced_name: str
    note: str
    admin_note: str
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
    sds_section15_list: List[SdsUpdateBodySection15]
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
    concentration_inequarity_sign_min: str
    concentration_inequarity_sign_max: str
    concentration_unit: str
    concentration_min: Optional[float]
    concentration_max: Optional[float]
    cas_list: List[GetSdsSdsProductSection3Cas]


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
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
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
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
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
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[GetSdsSection8JSOHMaterial]


class GetSdsSdsProductSection9BoilingPoint(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    boiling_point: str
    boiling_point_unit: str
    boiling_point_min: float
    boiling_point_max: float
    boiling_point_inequarity_sign_min: str
    boiling_point_inequarity_sign_max: str
    measurement_method: str
    deleted_at: Optional[datetime]


class GetSdsSdsProductSection9FlashPoint(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    flash_point: str
    flash_point_unit: str
    flash_point_min: float
    flash_point_max: float
    flash_point_inequarity_sign_min: str
    flash_point_inequarity_sign_max: str
    measurement_method: str
    deleted_at: Optional[datetime]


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


class GetSdsSdsProductSection15Cas(BaseModel):
    id: int
    sds_id: str
    sds_section15_material_id: int
    cas_number: str
    created_at: datetime
    updated_at: datetime
    deleted_at: datetime


class GetSdsSdsProductSection15Material(BaseModel):
    id: int
    sds_id: str
    sds_section15_id: int
    material_name: str
    cas_list: List[GetSdsSdsProductSection15Cas]
    created_at: datetime
    updated_at: datetime
    deleted_at: datetime


class GetSdsSdsProductSection15(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    law: str
    regulation1: str
    regulation2: str
    regulation3: str
    regulation4: str
    regulation5: str
    applicable: bool
    material_list: List[GetSdsSdsProductSection15Material]
    created_at: datetime
    updated_at: datetime
    deleted_at: datetime


class GetSdsSdsProduct(BaseModel):
    id: int
    name: str
    sds_id: str
    sds_section1_importers: List[GetSdsSdsProductSection1Importer]
    sds_section1_manufacturer: List[GetSdsSdsProductSection1Manufacturer]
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
    sds_section3: GetSdsSdsProductSection3
    sds_section8_acgih_list: List[GetSdsSection8ACGIH]
    sds_section8_dnel_dmel_list: List[GetSdsSection8DNELDMEL]
    sds_section8_jsoh_list: List[GetSdsSection8JSOH]
    sds_section9_list: List[GetSdsSdsProductSection9]
    sds_section9_flash_point_list: List[GetSdsSdsProductSection9FlashPoint]
    sds_section9_boiling_point_list: List[GetSdsSdsProductSection9BoilingPoint]
    sds_section15_list: List[GetSdsSdsProductSection15]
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
    replaced_name: str
    note: str
    admin_note: str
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
    company_id: str = Query(default=""),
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

        sdses = crud.sds.get_sdses(
            db=db,
            skip=page * limit,
            limit=limit,
            status_id_list=status_id_list,
            show_deleted_sds=show_deleted_sds,
            keywordList=keywordList,
            company_id=company_id,
            has_product=True,
            has_section1=False,
            has_section2=False,
            has_section3=True,
            has_section8=False,
            has_section8_acgih=False,
            has_section8_jsoh=False,
            has_section8_dnel_dmel=False,
            has_section9=False,
            has_section14=False,
            has_section15=False,
            has_assistant_log=True,
            has_assistant_log_cross_check=True,
            has_assistant_cannot_assort=True,
            has_user_reanalysis_comment=True,
            has_sds_type=True,
        )

        total = crud.sds.count_sdses(
            db=db,
            company_id=company_id,
            status_id_list=status_id_list,
            show_deleted_sds=show_deleted_sds,
            keywordList=keywordList,
        )

        res = jsonable_encoder({"sdses": sdses, "total": total,})
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/expired")
def get_expired_sdses(
    *, db: Session = Depends(deps.get_db),
):
    try:
        # 1次チェック中のSDSで1週間経過してるもの
        sdses = crud.sds.get_expired_sdses_from_first_check_processing(
            db,
            expired_days=7,
            status_id=StatusId.FIRST_CHECK_PROCESSING,
        )
        for_range = (len(sdses) // LIMIT) + 1
        for i in range(for_range):
            text = "以下のSDSが1次チェック開始後1週間を経過しています\n"
            for sds in sdses[i * LIMIT : i * LIMIT + LIMIT]:
                user_name = f"{sds.assistant_logs[0].user.last_name} {sds.assistant_logs[0].user.first_name}" if len(sds.assistant_logs)> 0 else ''  # noqa
                text += f"【企業名】{sds.company.name}【PDF名】{sds.id}: {sds.name}【ステータス】{StatusId(sds.status_id).to_admin_string()}【1次入力者】{user_name}\n"  # noqa
            sendSlackNotification(
                url=settings.SLACK_WEBHOOK_URL_GENERAL_CHANNEL, text=text,  # noqa
            )

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/{sds_uuid}", response_model=GetSds)
def get_sds(
    *,
    db: Session = Depends(deps.get_db),
    sds_uuid: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        sds = crud.sds.get_sds(
            db=db,
            uuid=sds_uuid,
            has_product=True,
            has_section1=True,
            has_section2=True,
            has_section3=True,
            has_section8=True,
            has_section8_acgih=True,
            has_section8_jsoh=True,
            has_section8_dnel_dmel=True,
            has_section9=True,
            has_section14=True,
            has_section15=True,
            has_assistant_log=True,
            has_assistant_log_cross_check=True,
            has_assistant_cannot_assort=True,
            has_user_reanalysis_comment=True,
            has_sds_type=True,
        )
        if sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        res = jsonable_encoder({"sds": sds,})
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put("/{sds_uuid}/assistant/log/start", response_model=UpdateAdminSdsStartWork)
def update_admin_sds_assistant_log(
    *,
    db: Session = Depends(deps.get_db),
    sds_uuid: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(db=db, uuid=sds_uuid, has_assistant_log=True)
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        # 複数人へのアサインはできないようにする
        if len(prev_sds.assistant_logs) > 0:
            return JSONResponse(status_code=400, content="Bad Request",)

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = SdsUpdateStatusId(status_id=StatusId.FIRST_CHECK_PROCESSING,)
        next_sds = crud.sds.update_sds_status_id(
            db=db, sds_id=prev_sds.uuid, obj_in=obj_in
        )

        obj_in_assistant_log = AssistantLogCreate(
            id=None,
            user_id=current_user.uuid,
            sds_id=sds_uuid,
            started_at=datetime.now(),
            ended_at=None,
            deleted_at=None,
        )
        assistant_log = crud.assistant_log.create(db=db, obj_in=obj_in_assistant_log)
        db.commit()

        res = jsonable_encoder({"sds": next_sds, "assistant_log": assistant_log,})
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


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
        prev_sds = crud.sds.get_sds(
            db=db, uuid=sds_uuid, has_assistant_log_cross_check=True
        )
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        # 複数人へのアサインはできないようにする
        if len(prev_sds.assistant_log_cross_checks) > 0:
            return JSONResponse(status_code=400, content="Bad Request",)

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = SdsUpdateStatusId(status_id=StatusId.SECOND_CHECK_PROCESSING,)
        next_sds = crud.sds.update_sds_status_id(
            db=db, sds_id=prev_sds.uuid, obj_in=obj_in
        )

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
        db.commit()

        res = jsonable_encoder(
            {"sds": next_sds, "assistant_log_cross_check": assistant_log_cross_check,}
        )
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put("/{sds_id}", response_model=UpdateSds)
async def update_sds(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    note: str = Body(default=""),
    admin_note: str = Body(default=""),
    name: str = Body(default=""),
    status_id: int = Body(default=""),
    published_at: str = Body(default=None),
    revised_at: str = Body(default=None),
    sds_section14: SdsUpdateBodySection14 = Body(default=""),
    updated_by: str = Body(default=""),
    sds_section8_list: List[SdsUpdateBodySection8] = Body(default=[]),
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
        prev_sds = crud.sds.get_sds(
            db=db,
            uuid=sds_id,
            has_product=True,
            has_section1=True,
            has_section2=True,
            has_section3=True,
            has_section8=True,
            has_section8_acgih=True,
            has_section8_jsoh=True,
            has_section8_dnel_dmel=True,
            has_section9=True,
            has_section14=True,
            has_section15=True,
            has_assistant_log=False,
            has_assistant_log_cross_check=False,
            has_assistant_cannot_assort=False,
            has_user_reanalysis_comment=False,
            has_sds_type=False,
        )
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # ユーザーが編集中または完了にした場合は編集できなくする
        if prev_sds.status_id >= StatusId.PROCESSED:
            return JSONResponse(status_code=400, content="Bad Request",)

        # Admin以外はステータス変更とファイル名変更をできなくする
        if supervisor.role_id <= RoleId.SUPERVISOR:
            status_id = prev_sds.status_id
            name = prev_sds.name

        crud.sds_section.update_section0(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsUpdate(
                id=prev_sds.id,
                uuid=sds_id,
                company_id=prev_sds.company_id,
                deleted_at=None,
                name=name,
                replaced_name=prev_sds.replaced_name,
                timestamp=prev_sds.timestamp,
                updated_by=updated_by,
                published_at=published_at,
                revised_at=revised_at,
                status_id=status_id,
                note=note,
                admin_note=admin_note,
                sds_section8_list=[],
                sds_section14=schemas.SdsSection14Update(
                    id=prev_sds.sds_section14.id,
                    sds_id=sds_id,
                    un_number=sds_section14.un_number,
                ),
                sds_products=[],
            ),
        )

        orm_products = crud.sds_section.update_products(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsProductUpdate(
                    id=product.id,
                    name=product.name,
                    sds_id=sds_id,
                    sds_section15_list=[],
                    sds_section1_importers=[],
                    sds_section1_manufacturers=[],
                    sds_section2_ghs=schemas.SdsSection2GhsUpdate(
                        id=product.sds_section2_ghs.id,
                        sds_id=sds_id,
                        sds_product_id=product.id,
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
                        deleted_at=parse_datetime_string(
                            product.sds_section2_ghs.deleted_at
                        ),
                    ),
                    sds_section2_label=schemas.SdsSection2LabelUpdate(
                        id=product.sds_section2_label.id,
                        sds_id=sds_id,
                        sds_product_id=product.id,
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
                        deleted_at=parse_datetime_string(
                            product.sds_section2_label.deleted_at
                        ),
                    ),
                    sds_section2_ghs_reproductive_toxicities=[],
                    sds_section2_ghs_toxicity_single_exposures=[],
                    sds_section2_ghs_toxicity_repeated_exposures=[],
                    sds_section3=schemas.SdsSection3Update(
                        id=product.sds_section3.id,
                        sds_id=sds_id,
                        sds_product_id=product.id,
                        composition=product.sds_section3.composition,
                        material_list=[],
                    ),
                    sds_section8_jsoh_list=[],
                    sds_section8_dnel_dmel_list=[],
                    sds_section8_acgih_list=[],
                    sds_section9_list=[],
                    deleted_at=parse_datetime_string(product.deleted_at),
                )
                for product in products
            ],
        )
        crud.sds_section.update_section1_importers(
            db=db,
            sds_id=sds_id,
            obj_in_importers=[
                schemas.SdsSection1ImporterUpdate(
                    id=importer.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    name=importer.name,
                    address=importer.address,
                    phone=importer.phone,
                    email=importer.email,
                    deleted_at=parse_datetime_string(importer.deleted_at),
                )
                for i, product in enumerate(products)
                for importer in product.sds_section1_importers
            ],
        )

        crud.sds_section.update_section1_manufacturers(
            db=db,
            sds_id=sds_id,
            obj_in_manufacturer=[
                schemas.SdsSection1ManufacturerUpdate(
                    id=manufacturer.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    name=manufacturer.name,
                    address=manufacturer.address,
                    phone=manufacturer.phone,
                    email=manufacturer.email,
                    deleted_at=parse_datetime_string(manufacturer.deleted_at),
                )
                for i, product in enumerate(products)
                for manufacturer in product.sds_section1_manufacturers
            ],
        )

        crud.sds_section.update_section2_ghs(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection2GhsUpdate(
                    id=product.sds_section2_ghs.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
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
                    hazardous_to_the_aquatic_environment_acute=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,
                    hazardous_to_the_aquatic_environment_long_term=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,
                    hazardous_to_the_ozone_layer=product.sds_section2_ghs.hazardous_to_the_ozone_layer,
                    deleted_at=parse_datetime_string(
                        product.sds_section2_ghs.deleted_at
                    ),
                )
                for i, product in enumerate(products)
            ],
        )

        crud.sds_section.update_section2_label(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection2LabelUpdate(
                    id=product.sds_section2_label.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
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
                    deleted_at=parse_datetime_string(
                        product.sds_section2_label.deleted_at
                    ),
                )
                for i, product in enumerate(products)
            ],
        )

        crud.sds_section.update_section2_reproductive_toxicity(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection2GhsReproductiveToxicityUpdate(
                    id=toxicity.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    text=toxicity.text,
                    deleted_at=parse_datetime_string(toxicity.deleted_at),
                )
                for i, product in enumerate(products)
                for toxicity in product.sds_section2_ghs_reproductive_toxicities
            ],
        )

        crud.sds_section.update_section2_single_exposures(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection2GhsToxicitySingleExposureUpdate(
                    id=toxicity.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    text=toxicity.text,
                    deleted_at=parse_datetime_string(toxicity.deleted_at),
                )
                for i, product in enumerate(products)
                for toxicity in product.sds_section2_ghs_toxicity_single_exposures
            ],
        )

        crud.sds_section.update_section2_repeated_exposures(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection2GhsToxicityRepeatedExposureUpdate(
                    id=toxicity.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    text=toxicity.text,
                    deleted_at=parse_datetime_string(toxicity.deleted_at),
                )
                for i, product in enumerate(products)
                for toxicity in product.sds_section2_ghs_toxicity_repeated_exposures
            ],
        )

        crud.sds_section.update_section3(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection3Update(
                    id=product.sds_section3.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    composition=product.sds_section3.composition,
                    material_list=[
                        schemas.SdsSection3MaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            sds_section3_id=material.sds_section3_id,
                            material_name=material.material_name,
                            concentration=material.concentration,
                            encs_number=material.encs_number,
                            ishl_number=material.ishl_number,
                            concentration_inequarity_sign_min=material.concentration_inequarity_sign_min,
                            concentration_inequarity_sign_max=material.concentration_inequarity_sign_max,
                            concentration_unit=material.concentration_unit,
                            concentration_min=material.concentration_min,
                            concentration_max=material.concentration_max,
                            deleted_at=parse_datetime_string(material.deleted_at),
                            cas_list=[
                                schemas.SdsSection3CasUpdate(
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section3_material_id=cas.sds_section3_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=parse_datetime_string(cas.deleted_at),
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in product.sds_section3.material_list
                    ],
                )
                for i, product in enumerate(products)
            ],
        )

        crud.sds_section.update_section8(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection8Update(
                    id=section8.id,
                    sds_id=sds_id,
                    skin_protection=section8.skin_protection,
                    deleted_at=parse_datetime_string(section8.deleted_at),
                )
                for section8 in sds_section8_list
            ],
        )

        crud.sds_section.update_section8_acgih(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection8ACGIHUpdate(
                    id=section8.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    category=section8.category,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    deleted_at=parse_datetime_string(section8.deleted_at),
                    material_list=[
                        schemas.SdsSection8ACGIHMaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            material_name=material.material_name,
                            sds_section8_acgih_id=material.sds_section8_acgih_id,
                            deleted_at=parse_datetime_string(material.deleted_at),
                            cas_list=[
                                schemas.SdsSection8ACGIHCasUpdate(
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section8_acgih_material_id=cas.sds_section8_acgih_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=parse_datetime_string(cas.deleted_at),
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section8.material_list
                    ],
                )
                for i, product in enumerate(products)
                for section8 in product.sds_section8_acgih_list
            ],
        )

        crud.sds_section.update_section8_jsoh(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection8JSOHUpdate(
                    id=section8.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    category_concentration=section8.category_concentration,
                    category_dust=section8.category_dust,
                    category_dust_respirable=section8.category_dust_respirable,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    deleted_at=parse_datetime_string(section8.deleted_at),
                    material_list=[
                        schemas.SdsSection8JSOHMaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            material_name=material.material_name,
                            sds_section8_jsoh_id=material.sds_section8_jsoh_id,
                            deleted_at=parse_datetime_string(material.deleted_at),
                            cas_list=[
                                schemas.SdsSection8JSOHCasUpdate(
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section8_jsoh_material_id=cas.sds_section8_jsoh_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=parse_datetime_string(cas.deleted_at),
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section8.material_list
                    ],
                )
                for i, product in enumerate(products)
                for section8 in product.sds_section8_jsoh_list
            ],
        )

        crud.sds_section.update_section8_dnel_dmel(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection8DNELDMELUpdate(
                    id=section8.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    category_user=section8.category_user,
                    category_term=section8.category_term,
                    category_dust_route=section8.category_dust_route,
                    category_measurement=section8.category_measurement,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    deleted_at=parse_datetime_string(section8.deleted_at),
                    material_list=[
                        schemas.SdsSection8DNELDMELMaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            sds_section8_dnel_dmel_id=material.sds_section8_dnel_dmel_id,
                            material_name=material.material_name,
                            deleted_at=parse_datetime_string(material.deleted_at),
                            cas_list=[
                                schemas.SdsSection8DNELDMELCasUpdate(
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section8_dnel_dmel_material_id=cas.sds_section8_dnel_dmel_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=parse_datetime_string(cas.deleted_at),
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section8.material_list
                    ],
                )
                for i, product in enumerate(products)
                for section8 in product.sds_section8_dnel_dmel_list
            ],
        )

        crud.sds_section.update_section9(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection9Update(
                    id=section9.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    condition=section9.condition,
                    flash_point=section9.flash_point,
                    physical_condition=section9.physical_condition,
                    form=section9.form,
                    measurement_method=section9.measurement_method,
                    deleted_at=parse_datetime_string(section9.deleted_at),
                )
                for i, product in enumerate(products)
                for section9 in product.sds_section9_list
            ],
        )

        crud.sds_section.update_section9_flash_point(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection9FlashPointUpdate(
                    id=flash_point.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    flash_point=flash_point.flash_point,
                    flash_point_unit=flash_point.flash_point_unit,
                    flash_point_min=flash_point.flash_point_min,
                    flash_point_max=flash_point.flash_point_max,
                    flash_point_inequarity_sign_min=flash_point.flash_point_inequarity_sign_min,
                    flash_point_inequarity_sign_max=flash_point.flash_point_inequarity_sign_max,
                    measurement_method=flash_point.measurement_method,
                    deleted_at=flash_point.deleted_at,
                )
                for i, product in enumerate(products)
                for flash_point in product.sds_section9_flash_point_list
            ]
        )

        crud.sds_section.update_section9_boiling_point(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection9BoilingPointUpdate(
                    id=boiling_point.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    boiling_point=boiling_point.boiling_point,
                    boiling_point_unit=boiling_point.boiling_point_unit,
                    boiling_point_min=boiling_point.boiling_point_min,
                    boiling_point_max=boiling_point.boiling_point_max,
                    boiling_point_inequarity_sign_min=boiling_point.boiling_point_inequarity_sign_min,
                    boiling_point_inequarity_sign_max=boiling_point.boiling_point_inequarity_sign_max,
                    measurement_method=boiling_point.measurement_method,
                    deleted_at=boiling_point.deleted_at,
                )
                for i, product in enumerate(products)
                for boiling_point in product.sds_section9_boiling_point_list
            ]
        )

        crud.sds_section.update_section14(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSection14Update(
                id=sds_section14.id,
                sds_id=sds_id,
                deleted_at=None,
                un_number=sds_section14.un_number,
            ),
        )

        crud.sds_section.update_section15(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection15Update(
                    id=section15.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    law=section15.law,
                    regulation1=section15.regulation1,
                    regulation2=section15.regulation2,
                    regulation3=section15.regulation3,
                    regulation4=section15.regulation4,
                    regulation5=section15.regulation5,
                    applicable=section15.applicable,
                    deleted_at=parse_datetime_string(section15.deleted_at),
                    material_list=[
                        schemas.SdsSection15MaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            sds_section15_id=material.sds_section15_id,
                            material_name=material.material_name,
                            deleted_at=parse_datetime_string(material.deleted_at),
                            cas_list=[
                                schemas.SdsSection15CasUpdate(
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section15_material_id=cas.sds_section15_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=parse_datetime_string(cas.deleted_at),
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section15.material_list
                    ],
                )
                for i, product in enumerate(products)
                for section15 in product.sds_section15_list
            ],
        )
        db.commit()
        db.close()

        return JSONResponse(content=jsonable_encoder({}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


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
            return JSONResponse(status_code=400, content="Bad Request",)

        # DBに保存
        crud.sds.update_sds_status_id(db=db, sds_id=prev_sds.uuid, obj_in=obj_in)

        db.commit()

        return JSONResponse(content=jsonable_encoder({}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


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
                StatusId.FIRST_CHECK_PROCESSING,
                StatusId.FIRST_CHECK_DONE,
                StatusId.SECOND_CHECK_PROCESSING,
            ]:
                return JSONResponse(content="分析中のデータは削除できません", status_code=400)
        sdses = crud.sds.updateDeletedAtBulk(
            db=db, uuid_list=sds_uuid_list, deleted_at=datetime.now(),
        )
        db.commit()
        res = jsonable_encoder(sdses)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content="処理中にエラーが発生しました。時間を置いて再度実行してください。", status_code=400)
