import base64
import datetime
import os
import re
import time
import traceback
import uuid
from typing import Any, List, Optional

import requests
from app import crud, schemas
from app.api import deps
from app.constant.constant import LIMIT
from app.constant.enum import LanguageId, PlanId, RoleId, StatusId
from app.core.config import settings
from app.core.security import generate_jwt_token, get_random_password_string
from app.crud.crud_stripe import (stripe_billing_portal_session_create,
                                  stripe_payment_method_delete,
                                  stripe_payment_method_index,
                                  stripe_promotion_index,
                                  stripe_subscription_delete,
                                  stripe_subscription_schedule_create,
                                  stripe_subscription_schedule_show,
                                  stripe_subscription_schedule_update,
                                  stripe_subscription_show)
from app.models.user import User
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from app.plugin.hubspot import (api_search_contact_by_email,
                                api_update_contact_status, create_new_contact)
from app.plugin.slack import sendSlackNotification
from app.plugin.storage_check import check_sds_exists_and_password_protected
from app.schemas.company import CompanyUpdate
from app.schemas.sds import SdsCreate
from app.schemas.sds_section8 import SdsSection8Create
from app.schemas.sds_section14 import SdsSection14Create
from app.schemas.sds_type import SdsTypeCreate
from app.schemas.user import UserCreate
from app.schemas.whitelist_ip import WhitelistIpCreate
from fastapi import (APIRouter, BackgroundTasks, Body, Depends, Form,
                     HTTPException, Path, Query)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from pydantic.networks import EmailStr, IPvAnyAddress
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


class GetPaymentMethodsDataUnitCardChecks(BaseModel):
    address_line1_check: Any
    address_postal_code_check: Any
    cvc_check: str


class GetPaymentMethodsDataUnitCardNetworks(BaseModel):
    available: List[str]
    preferred: Any


class GetPaymentMethodsDataUnitCardThreeDSecureUsage(BaseModel):
    supported: bool


class GetPaymentMethodsDataUnitCard(BaseModel):
    brand: str
    checks: GetPaymentMethodsDataUnitCardChecks
    country: str
    exp_month: int
    exp_year: int
    fingerprint: str
    funding: str
    generated_from: Any
    last4: str
    networks: GetPaymentMethodsDataUnitCardNetworks
    three_d_secure_usage: GetPaymentMethodsDataUnitCardThreeDSecureUsage
    wallet: Any


class GetPaymentMethodsDataUnitBillingDetailsAddress(BaseModel):
    city: str
    country: str
    line1: str
    line2: str
    postal_code: str
    state: str


class GetPaymentMethodsDataUnitBillingDetails(BaseModel):
    address: GetPaymentMethodsDataUnitBillingDetailsAddress
    email: str
    name: str
    phone: str


class GetPaymentMethodsDataUnit(BaseModel):
    id: str
    object: str
    billing_details: GetPaymentMethodsDataUnitBillingDetails
    card: GetPaymentMethodsDataUnitCard
    created: int
    customer: str
    livemode: bool
    metadata: Any
    type: str


class GetPaymentMethods(BaseModel):
    object: str
    data: List
    has_more: bool
    url: str


class SdsUpdateBodySection14(BaseModel):
    id: int
    sds_id: str
    un_number: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodySection8(BaseModel):
    id: int
    sds_id: str
    skin_protection: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodySection8ACGIHCas(BaseModel):
    id: int
    sds_id: str
    sds_section8_acgih_material_id: int
    cas_number: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodySection8ACGIHMaterial(BaseModel):
    id: int
    sds_id: str
    material_name: str
    sds_section8_acgih_id: int
    deleted_at: Optional[datetime.datetime]
    cas_list: List[SdsUpdateBodySection8ACGIHCas]


class SdsUpdateBodySection8ACGIH(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    category_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    deleted_at: Optional[datetime.datetime]
    material_list: List[SdsUpdateBodySection8ACGIHMaterial]


class SdsUpdateBodySection8DNELDMELCas(BaseModel):
    id: int
    sds_id: str
    sds_section8_dnel_dmel_material_id: int
    cas_number: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodySection8DNELDMELMaterial(BaseModel):
    id: int
    sds_id: str
    sds_section8_dnel_dmel_id: int
    material_name: str
    deleted_at: Optional[datetime.datetime]
    cas_list: List[SdsUpdateBodySection8DNELDMELCas]


class SdsUpdateBodySection8DNELDMEL(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    category_user_id: int
    category_term_id: int
    category_dust_route_id: int
    category_measurement_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    deleted_at: Optional[datetime.datetime]
    material_list: List[SdsUpdateBodySection8DNELDMELMaterial]


class SdsUpdateBodySection8JSOHCas(BaseModel):
    id: int
    sds_id: str
    sds_section8_jsoh_material_id: int
    cas_number: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodySection8JSOHMaterial(BaseModel):
    id: int
    sds_id: str
    sds_section8_jsoh_id: int
    material_name: str
    deleted_at: Optional[datetime.datetime]
    cas_list: List[SdsUpdateBodySection8JSOHCas]


class SdsUpdateBodySection8JSOH(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    category_concentration_id: int
    category_dust_id: int
    category_dust_respirable_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    deleted_at: Optional[datetime.datetime]
    material_list: List[SdsUpdateBodySection8JSOHMaterial]


# Properties to receive via API on update
class SdsSection15CasUpdate(BaseModel):
    id: int
    sds_id: str
    sds_section15_material_id: int
    cas_number: str
    deleted_at: Optional[datetime.datetime] = None


class SdsSection15MaterialUpdate(BaseModel):
    id: int
    sds_id: str
    sds_section15_id: int
    material_name: str
    cas_list: List[SdsSection15CasUpdate]
    deleted_at: Optional[datetime.datetime] = None


class SdsUpdateBodySection15(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    law_id: int
    regulation1_id: int
    regulation2_id: int
    regulation3_id: int
    regulation4_id: int
    regulation5_id: int
    applicable: bool
    material_list: List[SdsSection15MaterialUpdate]
    deleted_at: Optional[datetime.datetime] = None


class SdsUpdateBodySection3Cas(BaseModel):
    id: int
    sds_id: str
    sds_section3_material_id: int
    cas_number: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodySection3Material(BaseModel):
    id: int
    sds_id: str
    sds_section3_id: int
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    concentration_inequality_sign: int
    concentration_unit: str
    concentration_min: Optional[float]
    concentration_max: Optional[float]
    deleted_at: Optional[datetime.datetime]
    cas_list: List[SdsUpdateBodySection3Cas]


class SdsUpdateBodySection3(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    composition_id: int
    deleted_at: Optional[datetime.datetime]
    material_list: List[SdsUpdateBodySection3Material]


class SdsUpdateBodySection9BoilingPoint(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    boiling_point: str
    boiling_point_unit: str
    boiling_point_min: float
    boiling_point_max: float
    boiling_point_inequality_sign: int
    measurement_method: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodySection9FlashPoint(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    flash_point: str
    flash_point_unit: str
    flash_point_min: float
    flash_point_max: float
    flash_point_inequality_sign: int
    measurement_method: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodySection9(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    condition: str
    flash_point: str
    physical_condition: str
    form: str
    measurement_method: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodyImporter(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodyManufacturer(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    name: str
    address: str
    phone: str
    email: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodySection2Label(BaseModel):
    id: int
    sds_id: str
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
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodySection2Ghs(BaseModel):
    id: int
    sds_id: str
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
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodyReproductiveToxicity(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    text: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodyToxicitySingleExposure(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    text: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodyToxicityRepeatedExposure(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    text: str
    deleted_at: Optional[datetime.datetime]


class SdsUpdateBodyProduct(BaseModel):
    id: int
    sds_id: str
    name: str
    deleted_at: Optional[datetime.datetime]
    sds_section1_importers: List[SdsUpdateBodyImporter]
    sds_section1_manufacturers: List[SdsUpdateBodyManufacturer]
    sds_section2_label: SdsUpdateBodySection2Label
    sds_section2_ghs: SdsUpdateBodySection2Ghs
    sds_section2_ghs_reproductive_toxicities: List[SdsUpdateBodyReproductiveToxicity]
    sds_section2_ghs_toxicity_single_exposures: List[
        SdsUpdateBodyToxicitySingleExposure
    ]
    sds_section2_ghs_toxicity_repeated_exposures: List[
        SdsUpdateBodyToxicityRepeatedExposure
    ]
    sds_section3: SdsUpdateBodySection3
    sds_section8_acgih_list: List[SdsUpdateBodySection8ACGIH]
    sds_section8_dnel_dmel_list: List[SdsUpdateBodySection8DNELDMEL]
    sds_section8_jsoh_list: List[SdsUpdateBodySection8JSOH]
    sds_section9_list: List[SdsUpdateBodySection9]
    sds_section9_flash_point_list: List[SdsUpdateBodySection9FlashPoint]
    sds_section9_boiling_point_list: List[SdsUpdateBodySection9BoilingPoint]
    sds_section15_list: List[SdsUpdateBodySection15]


class GetSdsExportUnit(BaseModel):
    section1: List[List[str]]
    section2: List[List[str]]
    section3: List[List[str]]
    section9: List[List[str]]
    section14: List[List[str]]


class GetSdsExport(BaseModel):
    sdses: List[GetSdsExportUnit]


class GetSdsSection8(BaseModel):
    skin_protection: str


class GetSdsSection8ACGIHCas(BaseModel):
    id: int
    sds_id: str
    sds_section8_acgih_material_id: str
    cas_number: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime.datetime]


class GetSdsSection8ACGIHMaterial(BaseModel):
    id: int
    sds_id: str
    sds_section8_acgih_id: str
    material_name: str
    cas_list: List
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime.datetime]


class GetSdsSection8ACGIH(BaseModel):
    category_id: int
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
    deleted_at: Optional[datetime.datetime]


class GetSdsSection8DNELDMELMaterial(BaseModel):
    id: int
    sds_id: str
    sds_section8_dnel_dmel_id: str
    material_name: str
    cas_list: List[GetSdsSection8DNELDMELCas]
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime.datetime]


class GetSdsSection8DNELDMEL(BaseModel):
    category_user_id: int
    category_term_id: int
    category_dust_route_id: int
    category_measurement_id: int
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
    deleted_at: Optional[datetime.datetime]


class GetSdsSection8JSOHMaterial(BaseModel):
    id: int
    sds_id: str
    sds_section8_jsoh_id: str
    material_name: str
    cas_list: List[GetSdsSection8JSOHCas]
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime.datetime]


class GetSdsSection8JSOH(BaseModel):
    category_concentration_id: int
    category_dust_id: int
    category_dust_respirable_id: int
    concentration: Optional[float]
    concentration_note: str
    concentration_unit: str
    amount: Optional[float]
    amount_note: str
    amount_unit: str
    other: str
    material_list: List[GetSdsSection8JSOHMaterial]


class GetSdsSdsProductSection3Cas(BaseModel):
    id: int
    cas_number: str
    sds_id: str
    sds_section3_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime.datetime]
    sds_section8_acgih_list: List[GetSdsSection8ACGIH]
    sds_section8_dnel_dmel_list: List[GetSdsSection8DNELDMEL]
    sds_section8_jsoh_list: List[GetSdsSection8JSOH]


class GetSdsSdsProductSection3Material(BaseModel):
    id: int
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    sds_id: str
    sds_product_id: str
    concentration_inequality_sign: int
    concentration_unit: str
    concentration_min: Optional[float]
    concentration_max: Optional[float]
    cas_list: List[GetSdsSdsProductSection3Cas]


class GetSdsSdsProductSection3(BaseModel):
    id: int
    composition_id: int
    sds_id: str
    sds_product_id: str
    material_list: List[GetSdsSdsProductSection3Material]


class GetSdsSdsProductSection9BoilingPoint(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    boiling_point: str
    boiling_point_unit: str
    boiling_point_min: float
    boiling_point_max: float
    boiling_point_inequality_sign: int
    measurement_method: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime.datetime]


class GetSdsSdsProductSection9FlashPoint(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    flash_point: str
    flash_point_unit: str
    flash_point_min: float
    flash_point_max: float
    flash_point_inequality_sign: int
    measurement_method: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime.datetime]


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
    deleted_at: Optional[datetime.datetime]


class GetSdsSdsProductSection1Importer(BaseModel):
    id: int
    name: str
    address: str
    phone: str
    sds_id: str
    sds_product_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime.datetime]


class GetSdsSdsProductSection1Manufacturer(BaseModel):
    id: int
    name: str
    address: str
    phone: str
    sds_id: str
    sds_product_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime.datetime]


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
    deleted_at: Optional[datetime.datetime]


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
    deleted_at: Optional[datetime.datetime]


class GetSdsSdsSection2GhsReproductiveToxicity(BaseModel):
    id: int
    sds_id: str
    text: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    deleted_at: Optional[datetime.datetime]


class GetSdsSdsSection2GhsToxicitySingleExposure(BaseModel):
    id: int
    sds_id: str
    text: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    deleted_at: Optional[datetime.datetime]


class GetSdsSdsSection2GhsToxicityRepeatedExposure(BaseModel):
    id: int
    sds_id: str
    text: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    deleted_at: Optional[datetime.datetime]


class GetSdsSdsProductSection15Cas(BaseModel):
    id: int
    sds_id: str
    sds_section15_material_id: int
    cas_number: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    deleted_at: datetime.datetime


class GetSdsSdsProductSection15Material(BaseModel):
    id: int
    sds_id: str
    sds_section15_id: int
    material_name: str
    cas_list: List[GetSdsSdsProductSection15Cas]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    deleted_at: datetime.datetime


class GetSdsSdsProductSection15(BaseModel):
    id: int
    sds_id: str
    sds_product_id: int
    law_id: int
    regulation1_id: int
    regulation2_id: int
    regulation3_id: int
    regulation4_id: int
    regulation5_id: int
    applicable: bool
    material_list: List[GetSdsSdsProductSection15Material]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    deleted_at: datetime.datetime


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
    sds_section9_list: List[GetSdsSdsProductSection9]
    sds_section9_flash_point_list: List[GetSdsSdsProductSection9FlashPoint]
    sds_section9_boiling_point_list: List[GetSdsSdsProductSection9BoilingPoint]
    sds_section15_list: List[GetSdsSdsProductSection15]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    deleted_at: Optional[datetime.datetime]


class GetSdsSdsSection14(BaseModel):
    id: int
    sds_id: str
    un_number: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    deleted_at: Optional[datetime.datetime]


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
    published_at: Optional[datetime.datetime]
    revised_at: Optional[datetime.datetime]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    deleted_at: Optional[datetime.datetime]
    sds_section14: GetSdsSdsSection14
    sds_products: List[GetSdsSdsProduct]


class GetSds(BaseModel):
    sds: GetSdsExportUnit


@router.get("/{company_id}", response_model=schemas.Company)
def get_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        company = crud.company.get_by_uuid(db=db, uuid=company_id,)

        res = jsonable_encoder(company)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get(
    "/{company_id}/payment/methods", response_model=GetPaymentMethods,
)
def get_company_payment_methods(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
):
    try:
        company = crud.company.get_by_uuid(db=db, uuid=company_id,)
        if company is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        customer = stripe_payment_method_index(
            customer_id=company.customer_id,)

        res = jsonable_encoder(customer)
        return JSONResponse(content=res)
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=500, content="Server error",)


@router.post("/{company_id}/portal", response_model=schemas.Company)
def get_company_customer_portal(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    url: str = Body(default="", embed=True),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        company = crud.company.get_by_uuid(db=db, uuid=company_id,)
        if company is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        session = stripe_billing_portal_session_create(
            customer_id=company.customer_id, return_url=url
        )

        res = jsonable_encoder(session)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/{company_id}/users", response_model=schemas.User)
def get_company_users(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        users = crud.company.get_company_users(db=db, company_id=company_id)

        res = jsonable_encoder(users)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/{company_id}/whitelist_ips", response_model=schemas.WhitelistIp)
def get_company_whitelist_ips(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        whitelist_ips = crud.whitelist_ip.get_multi_by_company_id(
            db=db, company_id=company_id
        )

        res = jsonable_encoder(whitelist_ips)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/{company_id}/subscription", response_model=schemas.Company)
def get_company_subscription(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        company = crud.company.get_by_uuid(db=db, uuid=company_id,)
        if company is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        # サブスクリプションデータを取得
        subscription = stripe_subscription_show(
            subscription_id=company.subscription_id,
        )

        res = jsonable_encoder(subscription)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/{company_id}/users", response_model=schemas.User)
def create_company_user(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    first_name: str = Body(""),
    last_name: str = Body(""),
    middle_name: str = Body(""),
    email: EmailStr = Body(None),
    department: str = Body(""),
    position: str = Body(""),
    phone: str = Body(""),
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        first_name(str): 招待したユーザーの姓
        last_name(str): 招待したユーザーの名
        middle_name(str): 招待したユーザーのミドルネーム
        email(str): 招待したユーザーのemail
        department(str): 招待したユーザーのdepartment
        position(str): 招待したユーザーのposition
        phone(str): 招待したユーザーのphone
        password(str): 招待したユーザーのpassword
    Returns:
        None
    """
    try:
        user = crud.user.get_by_email(db, email=email)
        if user:
            return JSONResponse(
                status_code=400,
                content="The user with this username already exists in the system.",
            )

        user_id = str(uuid.uuid4())
        password = get_random_password_string(10)
        user_in = UserCreate(
            uuid=user_id,
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            email=email,
            department=department,
            position=position,
            phone=phone,
            company_id=company_id,
            password=password,
            is_active=False,
            role_id=RoleId.DEFAULT,
        )
        user = crud.user.create(db, obj_in=user_in)

        activation_token = generate_jwt_token(
            uuid=user_id, delta=datetime.timedelta(hours=24))

        send_email(
            toList=[email],
            subject=f"[ケミカン]{current_user.last_name}様からケミカンに招待されています",  # noqa
            mime_type="html",
            content=f"""
{last_name}様<br>
<br>
お世話になります。ケミカンです。<br>
ケミカンは、SDSをアップロードするだけで、AI-OCRが自動でスキャンしデータ化するサービスです。<br>
<br>
以下のURLをクリックして、登録の完了をお願いいたします。<br>
<br>
{settings.ORIGIN_URL}/#/signup/activation?token={activation_token}<br>
初期パスワード: {password}<br>
<br>
URLの有効期限は24時間です。<br>
<br>
ぜひご利用くださいませ。<br>
<br>
<br>
<br>
<br>
<br>
-----<br>
SDSのデータ化は簡単２ステップです。<br>
1. {settings.ORIGIN_URL}/#/login にログイン<br>
2. データ化したいSDSをアップロード（無料プランは上限10件）<br>
<br>
ケミカンの詳しい使い方については、<a href="https://www.canva.com/design/DAFZOAnwzW8/2N0suO5sUNr08XrC237fnA/edit?utm_content=DAFZOAnwzW8&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton">こちら</a>をご覧ください。<br>
<br>
なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。<br>
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。<br>
<br>
ケミカンについて、オンラインで詳しくご説明することも可能です。<br>
以下の日程調整ツールでご都合の良い日時を1つお選びください。<br>
<br>
（30min）<br>
https://timerex.net/s/n-mogi.r9i_465f/17d58d5a<br>
（60min）<br>
https://timerex.net/s/n-mogi.r9i_465f/21a5a557<br>
<br>
どうぞよろしくお願いいたします。<br>
<br>
※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
<br>
ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
<br>
===================================<br>
株式会社ケミカン<br>
〒104-0045<br>
東京都中央区築地 3-7-1<br>
<br>
会社ウェブサイト： https://chemican.net/<br>
ケミカンウェブサイト： https://sdsocr.com/<br>
お問い合わせ： n-mogi.r9i@chemican.net<br>
===================================<br>
            """,
        )

        company = crud.company.get_by_uuid(db=db, uuid=company_id,)

        contact = api_search_contact_by_email(email)
        contact_exists = contact.total > 0

        if contact_exists:
            contact_id = contact.results[0].id
            hs_lead_status = contact.results[0].properties["hs_lead_status"]
            hubspot_url = (
                f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
            )
        else:
            service_name = "無料プラン"
            contact = create_new_contact(
                mail=email,
                company=company.name,
                phone=phone,
                firstname=first_name,
                lastname=last_name,
                service_name=service_name,
            )

            if contact is None:
                hubspot_url = "Error：詳細を確認してください"
            else:
                contact_id = contact.id
                hs_lead_status = contact.properties.get("hs_lead_status")
                # hs_lead_statusがNoneの場合のみステータスをNEWに変更する
                if hs_lead_status is None:
                    contact = api_update_contact_status(
                        contact_id=contact_id, status="NEW"
                    )
                hubspot_url = (
                    f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
                )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"新規ユーザーが追加されました\n企業名: {company.name}\n氏名: {last_name + middle_name + first_name}\nEmail: {email}\n部署名: {department}\n役職: {position}\n電話番号: {phone}\nHubspot URL: {hubspot_url}",  # noqa
        )

        db.commit()

        return user

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put(
    "/{company_id}", response_model=schemas.Company,
)
def update_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = Path(...),
    name: str = Body(..., min_length=1),
    phone: str = Body(..., min_length=1),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    """
    Args:
        name(str): companyテーブルのname。
        phone(str): companyテーブルのphone。フォーマットは+81312345678

    Returns:
        schemas.Company : schemas.Company Object

    Note:
        企業の基本情報をアップデート
    """
    try:
        # DB上の企業データと照合する
        prev_company = crud.company.get_by_uuid(db=db, uuid=company_id,)
        # DBに存在しなければエラー
        if prev_company is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        obj_in_company = CompanyUpdate(
            name=name,
            phone=phone,
            uuid=prev_company.uuid,
            customer_id=prev_company.customer_id,
            plan_id=prev_company.plan_id,
            subscription_id=prev_company.subscription_id,
            next_paid_at=prev_company.next_paid_at,
            subscribed_at=prev_company.subscribed_at,
            renewed_at=prev_company.renewed_at,
            deleted_at=prev_company.deleted_at,
        )

        # DBのアップデート
        next_company = crud.company.update(
            db, db_obj=prev_company, obj_in=obj_in_company,
        )

        db.commit()

        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/{company_id}/whitelist_ips", response_model=schemas.WhitelistIp)
def create_company_whitelist_ip(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    ip_address: IPvAnyAddress = Body("", embed=True),
    name: str = Body("", embed=True),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        ip_address(str): whitelist_ipテーブルのip_address。
    Returns:
        None
    """
    try:
        whitelist_ip = crud.whitelist_ip.get_by_company_id_and_ip_address(
            company_id=company_id, ip_address=ip_address.exploded, db=db
        )
        if whitelist_ip:
            return JSONResponse(status_code=400, content="このIPアドレスは既に登録されています。",)
        elif (
            client_ip != ip_address.exploded
            and len(
                crud.whitelist_ip.get_multi_by_company_id(
                    company_id=company_id, db=db)
            )
            == 0
        ):
            return JSONResponse(
                status_code=400, content="最初に登録するIPアドレスは、現在のIPアドレスと同じにしてください。",
            )
        whitelist_ip_in = WhitelistIpCreate(
            ip_address=ip_address.exploded, company_id=company_id, name=name,
        )
        whitelist_ip = crud.whitelist_ip.create(db, obj_in=whitelist_ip_in)

        db.commit()

        return whitelist_ip

    except HTTPException as e:
        db.rollback()
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content=e.detail,)
    except Exception:
        db.rollback()
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete("/{company_id}/users/{email}", response_model=schemas.User)
def delete_company_user(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    email: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        email(str): 削除するユーザーのemail
    Returns:
        None
    """
    try:
        user = crud.user.get_by_email(db, email=email)
        if user is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        user = crud.user.delete(db, email=email)

        company = crud.company.get_by_uuid(db=db, uuid=company_id,)

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"ユーザーが削除されました\n企業名: {company.name}\n氏名: {user.last_name + user.middle_name + user.first_name}\nEmail: {user.email}",  # noqa
        )

        db.commit()

        return user

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete(
    "/{company_id}/whitelist_ips/{ip_address}", response_model=schemas.WhitelistIp
)
def delete_company_whitelist_ip(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    ip_address: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        ip_address(str): 削除するIPアドレス
    Returns:
        None
    """
    try:
        if ip_address is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        whitelist_ip = crud.whitelist_ip.delete(
            db, company_id=company_id, ip_address=ip_address
        )

        db.commit()

        return whitelist_ip

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/{company_id}/subscription/schedule", response_model=schemas.Company)
def create_company_subscription_schedule(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    plan_id: int = Body(default=PlanId.FREE),
    customer_id: str = Body(default=""),
    description: str = Body(default=""),
    coupon_code: str = Body(default=""),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        plan_id(str): 顧客が選択したプランのid, m_planのidに対応
        customer_id(str): stripeの顧客id。cus_xxxxxxxという表記
        description(str): サブスクリプションのメモデータ
        coupon_code(str): クーポンコード

    Returns:
        stripe.SubscriptionSchedule : stripe.SubscriptionSchedule Object
    Note:
        クーポンが存在しない場合はエラーは発生させずに、クーポン無しでサブスクリプションを開始する
    """
    try:
        # DB上の企業データと照合する
        prev_company = crud.company.get_by_uuid(db=db, uuid=company_id,)
        if prev_company is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if prev_company.plan_id != PlanId.FREE:
            return JSONResponse(status_code=400, content="Bad Request",)
        prev_plan_id = prev_company.plan_id

        obj_in_subscription_schedule = dict(
            customer=customer_id,
            end_behavior="release",
            start_date=int(time.time()),
            phases=[
                {
                    "items": [
                        {"price": PlanId(plan_id).to_price_id(),
                         "quantity": 1, },
                    ],
                    "iterations": settings.STRIPE_SUBSCRIPTION_ITERATION,
                },
            ],
            metadata={"company_id": company_id, },
            default_settings={"description": description, },
        )

        # クーポンのID(promo_xxxxxx)を取得
        if coupon_code != "":
            promotions = stripe_promotion_index(coupon_code=coupon_code)
            if len(promotions["data"]) > 0:  # type: ignore
                obj_in_subscription_schedule["phases"][0][  # type: ignore
                    "coupon"
                ] = promotions["data"][0]["coupon"][
                    "id"
                ]  # type: ignore

        # サブスクリプションのスケジュールを作成
        schedule = stripe_subscription_schedule_create(
            obj_in_subscription_schedule,)

        # 作成したサブスクリプションのデータを取得し、current_period_end(次の支払日)を取得する
        subscription = stripe_subscription_show(
            subscription_id=schedule["subscription"]
        )

        # companyテーブルのplan_idのみをアップデート
        obj_in_company = CompanyUpdate(
            uuid=prev_company.uuid,
            name=prev_company.name,
            phone=prev_company.phone,
            customer_id=prev_company.customer_id,
            subscription_id=schedule["subscription"],
            plan_id=plan_id,
            next_paid_at=datetime.datetime.fromtimestamp(
                subscription["current_period_end"]
            ),
            renewed_at=datetime.datetime.fromtimestamp(
                schedule["current_phase"]["end_date"]
            ),
            subscribed_at=datetime.datetime.fromtimestamp(
                schedule["current_phase"]["start_date"]
            ),
        )

        # DBのアップデート
        next_company = crud.company.update(
            db, db_obj=prev_company, obj_in=obj_in_company,
        )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_PLAN,
            text=f"契約プランが変更されました\n企業名: {next_company.name}\n元契約プラン: {PlanId(prev_plan_id).to_string()}\n新契約プラン: {PlanId(next_company.plan_id).to_string()}\n契約日: {next_company.subscribed_at.strftime('%Y年%m月%d日 %H時%M分')}\n更新日: {next_company.renewed_at.strftime('%Y年%m月%d日 %H時%M分')}\nStripe: https://dashboard.stripe.com/{'' if settings.ENV=='prod' else 'test/'}customers/{next_company.customer_id}",  # noqa
        )

        db.commit()

        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put(
    "/{company_id}/subscription/schedule", response_model=schemas.Company,
)
def update_company_subscription_schedule(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = Path(...),
    plan_id: int = Body(default=PlanId.FREE, embed=True),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。

    Returns:
        stripe.SubscriptionSchedule : stripe.SubscriptionSchedule Object

    Note:
        アップグレードは今のプランをアップグレードし、ダウングレードは次回更新以降の契約をダウングレードする。
        そのため、ダウングレードはscheduleを追加する処理になる
    """
    try:
        # DB上の企業データと照合する
        prev_company = crud.company.get_by_uuid(db=db, uuid=company_id,)
        # DBに存在しなければエラー
        if prev_company is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 購読してなければエラー
        if prev_company.subscription_id == "":
            return JSONResponse(status_code=400, content="Bad Request",)
        # 同じプランでリクエストをしようとするとエラーにする
        if prev_company.plan_id == plan_id:
            return JSONResponse(status_code=400, content="Bad Request",)
        prev_plan_id = prev_company.plan_id

        # 更新前のサブスクリプションデータを取得
        prev_subscription = stripe_subscription_show(
            subscription_id=prev_company.subscription_id,
        )

        # 更新前のスケジュールデータを取得
        prev_subscription_schedule = stripe_subscription_schedule_show(
            subscription_schedule_id=prev_subscription["schedule"],
        )

        if PlanId(plan_id) > PlanId(prev_company.plan_id):
            # アップグレード
            stripe_subscription_schedule_update(
                subscription_schedule_id=prev_subscription_schedule["id"],
                subscription_schedule=dict(
                    proration_date=None,
                    phases=[
                        {
                            "items": [
                                {
                                    "price": PlanId(plan_id).to_price_id(),
                                    "quantity": 1,
                                },
                            ],
                            "start_date": prev_subscription_schedule["phases"][0][
                                "start_date"
                            ],
                            "end_date": prev_subscription_schedule["phases"][0][
                                "end_date"
                            ],
                        },
                    ],
                ),
            )

            # companyテーブルのplan_idのみをアップデート
            obj_in_company = CompanyUpdate(
                uuid=prev_company.uuid,
                name=prev_company.name,
                phone=prev_company.phone,
                customer_id=prev_company.customer_id,
                plan_id=plan_id,
                next_paid_at=prev_company.next_paid_at,
                subscribed_at=datetime.datetime.fromtimestamp(
                    prev_subscription_schedule["phases"][0]["start_date"]
                ),
                renewed_at=datetime.datetime.fromtimestamp(
                    prev_subscription_schedule["phases"][0]["end_date"],
                ),
                subscription_id=prev_company.subscription_id,
            )

            # DBのアップデート
            next_company = crud.company.update(
                db, db_obj=prev_company, obj_in=obj_in_company,
            )

            sendSlackNotification(
                url=settings.SLACK_WEBHOOK_URL_PLAN,
                text=f"契約プランが変更されました\n企業名: {next_company.name}\n元契約プラン: {PlanId(prev_plan_id).to_string()}\n新契約プラン: {PlanId(next_company.plan_id).to_string()}\n契約日: {next_company.subscribed_at.strftime('%Y年%m月%d日 %H時%M分')}\n更新日: {next_company.renewed_at.strftime('%Y年%m月%d日 %H時%M分')}\nStripe: https://dashboard.stripe.com/{'' if settings.ENV=='prod' else 'test/'}customers/{next_company.customer_id}",  # noqa
            )
        else:
            # ダウングレード
            stripe_subscription_schedule_update(
                subscription_schedule_id=prev_subscription_schedule["id"],
                subscription_schedule=dict(
                    proration_date=None,
                    phases=[
                        # 現在のphase(更新)
                        prev_subscription_schedule["phases"][0],
                        # 次のphase(更新)
                        {
                            "items": [
                                {
                                    "price": PlanId(plan_id).to_price_id(),
                                    "quantity": 1,
                                },
                            ],
                            "start_date": prev_subscription_schedule["phases"][0][
                                "end_date"
                            ],
                            "iterations": settings.STRIPE_SUBSCRIPTION_ITERATION,  # noqa
                        },
                    ],
                ),
            )
            # DBはアップデートしないが、返却する値を一定にするために、fetchする
            next_company = crud.company.get_by_uuid(db=db, uuid=company_id,)

            sendSlackNotification(
                url=settings.SLACK_WEBHOOK_URL_PLAN,
                text=f"契約プランが変更されました(ダウングレード)\n企業名: {next_company.name}\n元契約プラン: {PlanId(prev_plan_id).to_string()}\n新契約プラン: {PlanId(next_company.plan_id).to_string()}\n契約日: {next_company.subscribed_at.strftime('%Y年%m月%d日 %H時%M分')}\n更新日: {next_company.renewed_at.strftime('%Y年%m月%d日 %H時%M分')}\nStripe: https://dashboard.stripe.com/{'' if settings.ENV=='prod' else 'test/'}customers/{next_company.customer_id}",  # noqa
            )

        db.commit()

        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete(
    "/{company_id}", response_model=schemas.Stripe,
)
def delete_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = Path(...),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    """
    Args: company_id(str): companyテーブルのuuid。

    Returns: None

    Note:
        フリープランのみ削除を受け付ける
        stripe上の顧客データ(cus_xxxxxxx)は残しておくが、クレジットカード情報は削除する
    """
    try:
        # DB上の企業データと照合する
        prev_company = crud.company.get_by_uuid(db=db, uuid=company_id,)
        # DBに存在しなければエラー
        if prev_company is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 有料アカウントならエラー
        if prev_company.plan_id >= PlanId.STARTER:
            return JSONResponse(status_code=400, content="Bad Request",)

        if prev_company.subscription_id != "":
            stripe_subscription_delete(
                subscription_id=prev_company.subscription_id,)

        payments = stripe_payment_method_index(
            customer_id=prev_company.customer_id)

        for payment in payments["data"]:
            payment_id = payment["id"]

            stripe_payment_method_delete(payment_method_id=payment_id)

        # companyテーブルのplan_idをFREEにして、deleted_atにフラグを立てる
        obj_in_company = CompanyUpdate(
            uuid=prev_company.uuid,
            name=prev_company.name,
            phone=prev_company.phone,
            customer_id=prev_company.customer_id,
            plan_id=PlanId.FREE,
            next_paid_at=None,
            subscribed_at=None,
            renewed_at=None,
            subscription_id="",
            deleted_at=datetime.datetime.now(),
        )

        # DBのアップデート: 企業に属するuserにdeleted_atのフラグをつけてから, companyのdelted_atを更新する
        crud.user.delete_company_users(
            db, company_id=prev_company.uuid,
        )
        # comanyに登録されたホワイトリストIPアドレスを削除する
        crud.whitelist_ip.delete_company_whitelist_ips(
            db, company_id=prev_company.uuid,
        )

        next_company = crud.company.update(
            db, db_obj=prev_company, obj_in=obj_in_company,
        )

        db.commit()

        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/{company_id}/sdses", response_model=schemas.Company)
async def post_sdses(
    *,
    background_tasks: BackgroundTasks,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_list: list[schemas.SdsFile],
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    """
    Args: company_id(str): companyテーブルのuuid。
    Form: sds_list(list[UploadFile]): スキャンするファイルのデータ
    Returns: None
    Note:
        スキャンする前に、現在アップロードしているSDSの枚数をカウントして、上限に達していたらエラーを返す。フロントでも制御する予定
        Cloud Storageに読み取るSDSをアップロードする
    """
    try:
        # ファイルの数をカウントする
        count_sdses = crud.sds.count_sdses(db=db, company_id=company_id)
        # プランごとに設定されたファイル数を超えていたらエラー
        if count_sdses + len(sds_list) > PlanId(company.plan_id).to_max_upload():
            return JSONResponse(status_code=400, content="Bad Request",)
        obj_in_list: list[SdsCreate] = []
        for sds in sds_list:
            # アップロードするデータを初期化
            sds_uuid: str = sds.sds_uuid
            timestamp: int = sds.timestamp
            note: str = sds.note

            # DBに保存
            sds = SdsCreate(
                id=0,
                uuid=sds_uuid,
                company_id=company_id,
                deleted_at=None,
                name=sds.filename,
                replaced_name=sds.replaced_name,
                timestamp=timestamp,
                created_by=current_user.uuid,
                created_department=current_user.department,
                updated_by=current_user.uuid,
                published_at=None,
                revised_at=None,
                status_id=StatusId.ASSORT,
                note=note,
                admin_note="",
                sds_products=[],
                sds_section8_list=[
                    SdsSection8Create(
                        id=0,
                        sds_id=sds_uuid,
                        skin_protection='-',
                        deleted_at=None,
                    ),
                ],
                sds_section14=SdsSection14Create(
                    sds_id=sds_uuid, un_number="", deleted_at=None
                ),
                sds_type=SdsTypeCreate(
                    sds_id=sds_uuid,
                    language_id=LanguageId.OTHER,
                    fee=0,
                    is_embedded=False,
                    deleted_at=None,
                ),
            )
            obj_in_list.append(sds)
        sdses = crud.sds.create_bulk(db=db, list_obj_in=obj_in_list)

        company = crud.company.get_by_uuid(db=db, uuid=company_id)
        if company is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        contact = api_search_contact_by_email(current_user.email)
        contact_exists = contact.total > 0

        if contact_exists:
            contact_id = contact.results[0].id
            contact = api_update_contact_status(
                contact_id=contact_id, status="OPEN"
            )
            hubspot_url = (
                f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
            )
        else:
            service_name = "無料プラン"
            contact = create_new_contact(
                mail=current_user.email,
                company=company.name,
                phone=current_user.phone,
                firstname=current_user.first_name,
                lastname=current_user.last_name,
                service_name=service_name,
            )

            if contact is None:
                hubspot_url = "Error：詳細を確認してください"
            else:
                contact_id = contact.id
                contact = api_update_contact_status(
                    contact_id=contact_id, status="OPEN"
                )
                hubspot_url = (
                    f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
                )

        text = f"SDSがアップロードされました\n企業名: {company.name}\n契約プラン: {PlanId(company.plan_id).to_string()}\nアップロードした件数: {len(sds_list)}件\n氏名: {current_user.last_name + current_user.first_name}\nHubspot URL: {hubspot_url}"  # noqa

        # 無料プランの場合はアップロードされたSDSを通知する
        if company.plan_id == PlanId.FREE:
            text += "\nアップロードされたSDS:\n"
            for sds in sdses:
                text += f"  - {sds.name}\n"

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_SDS,
            text=text,
        )

        db.commit()

        return JSONResponse(content=jsonable_encoder({}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{company_id}/get_signed_url", response_model=list[schemas.SdsFileResponse]
)
async def post_sds_get_signed_url(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_list: list[schemas.SdsFile],
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    """
    Args: company_id(str): companyテーブルのuuid。
    Form: sds_list(list[SdsFileList]): スキャンするファイルのメタデータ
    Returns SdsFileListにCloud Storageの署名付きURLを追加
    Note:
        スキャンする前に、現在アップロードしているSDSの枚数をカウントして、上限に達していたらエラーを返す。フロントでも制御する予定
        Cloud Storageへアップロードする署名付きURLを取得する
    """
    try:
        # ファイルの数をカウントする
        count_sdses = crud.sds.count_sdses(db=db, company_id=company_id)
        # プランごとに設定されたファイル数を超えていたらエラー
        if count_sdses + len(sds_list) > PlanId(company.plan_id).to_max_upload():
            return JSONResponse(status_code=400, content="Bad Request",)

        res = []
        for sds in sds_list:
            metadata = {
                "x-goog-meta-sds_uuid": sds.sds_uuid,
                "x-goog-meta-timestamp": str(sds.timestamp),
                "x-goog-meta-company_id": company_id,
            }
            gcs_signed_url = crud.crud_storage.put_signed_url(
                metadata=metadata,
                filepath=f"sds/{company_id}/{sds.timestamp}.{sds.replaced_name}",
                filename=f"{sds.replaced_name}",
            )
            sds.gcs_signed_url = gcs_signed_url
            res.append(sds)
        return res

    except Exception as e:
        print(e)
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put("/{company_id}/sdses/delete", response_model=schemas.Sds)
def delete_company_sdses(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_uuid_list: list[str] = Form(...),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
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
            db=db, uuid_list=sds_uuid_list, deleted_at=datetime.datetime.now(),
        )

        db.commit()

        res = jsonable_encoder(sdses)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content="処理中にエラーが発生しました。時間を置いて再度実行してください。", status_code=400)


@router.put("/{company_id}/sdses/{sds_id}", response_model=schemas.Company)
async def update_sds(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_id: str = "",
    name: str = Body(default=""),
    note: str = Body(default=""),
    status_id: int = Body(default=0),
    published_at: str = Body(default=None),
    revised_at: str = Body(default=None),
    sds_section14: SdsUpdateBodySection14 = Body(default=""),
    updated_by: str = Body(default=""),
    sds_section8_list: List[SdsUpdateBodySection8] = Body(default=[]),
    products: List[SdsUpdateBodyProduct] = Body(default=[]),
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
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
            has_sds_type=False,
        )
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if prev_sds.status_id <= StatusId.SECOND_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)
        if status_id <= StatusId.SECOND_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)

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
                admin_note=prev_sds.admin_note,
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
                        deleted_at=product.sds_section2_ghs.deleted_at,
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
                        deleted_at=product.sds_section2_label.deleted_at,
                    ),
                    sds_section2_ghs_reproductive_toxicities=[],
                    sds_section2_ghs_toxicity_single_exposures=[],
                    sds_section2_ghs_toxicity_repeated_exposures=[],
                    sds_section3=schemas.SdsSection3Update(
                        id=product.sds_section3.id,
                        sds_id=sds_id,
                        sds_product_id=product.id,
                        composition_id=product.sds_section3.composition_id,
                        material_list=[],
                    ),
                    sds_section8_jsoh_list=[],
                    sds_section8_dnel_dmel_list=[],
                    sds_section8_acgih_list=[],
                    sds_section9_list=[],
                    deleted_at=product.deleted_at,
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
                    deleted_at=importer.deleted_at,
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
                    deleted_at=manufacturer.deleted_at,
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
                    hazardous_to_the_aquatic_environment_acute=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,  # noqa E501
                    hazardous_to_the_aquatic_environment_long_term=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,  # noqa E501
                    hazardous_to_the_ozone_layer=product.sds_section2_ghs.hazardous_to_the_ozone_layer,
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
                    deleted_at=product.sds_section2_label.deleted_at,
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
                    deleted_at=toxicity.deleted_at,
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
                    deleted_at=toxicity.deleted_at,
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
                    deleted_at=toxicity.deleted_at,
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
                    sds_product_id=product.sds_section3.sds_product_id,
                    deleted_at=product.sds_section3.deleted_at,
                    composition_id=product.sds_section3.composition_id,
                    material_list=[
                        schemas.SdsSection3MaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            sds_section3_id=material.sds_section3_id,
                            material_name=material.material_name,
                            concentration=material.concentration,
                            encs_number=material.encs_number,
                            ishl_number=material.ishl_number,
                            concentration_inequality_sign=material.concentration_inequality_sign,
                            concentration_unit=material.concentration_unit,
                            concentration_min=material.concentration_min,
                            concentration_max=material.concentration_max,
                            deleted_at=material.deleted_at,
                            cas_list=[
                                schemas.SdsSection3CasUpdate(
                                    id=cas.id,
                                    sds_section3_material_id=cas.sds_section3_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in product.sds_section3.material_list
                    ],
                )
                for i, product in enumerate(products)
            ]
        )

        crud.sds_section.update_section8(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection8Update(
                    id=section8.id,
                    sds_id=sds_id,
                    skin_protection=section8.skin_protection,
                    deleted_at=section8.deleted_at,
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
                    category_id=section8.category_id,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    deleted_at=section8.deleted_at,
                    material_list=[
                        schemas.SdsSection8ACGIHMaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            material_name=material.material_name,
                            sds_section8_acgih_id=material.sds_section8_acgih_id,
                            deleted_at=material.deleted_at,
                            cas_list=[
                                schemas.SdsSection8ACGIHCasUpdate(
                                    id=cas.id,
                                    sds_id=sds_id,
                                    sds_section8_acgih_material_id=cas.sds_section8_acgih_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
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
                    category_concentration_id=section8.category_concentration_id,
                    category_dust_id=section8.category_dust_id,
                    category_dust_respirable_id=section8.category_dust_respirable_id,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    deleted_at=section8.deleted_at,
                    material_list=[
                        schemas.SdsSection8JSOHMaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            material_name=material.material_name,
                            sds_section8_jsoh_id=material.sds_section8_jsoh_id,
                            deleted_at=material.deleted_at,
                            cas_list=[
                                schemas.SdsSection8JSOHCasUpdate(
                                    id=cas.id,
                                    sds_id=sds_id,
                                    sds_section8_jsoh_material_id=cas.sds_section8_jsoh_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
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
                    category_user_id=section8.category_user_id,
                    category_term_id=section8.category_term_id,
                    category_dust_route_id=section8.category_dust_route_id,
                    category_measurement_id=section8.category_measurement_id,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    deleted_at=section8.deleted_at,
                    material_list=[
                        schemas.SdsSection8DNELDMELMaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            sds_section8_dnel_dmel_id=material.sds_section8_dnel_dmel_id,
                            material_name=material.material_name,
                            deleted_at=material.deleted_at,
                            cas_list=[
                                schemas.SdsSection8DNELDMELCasUpdate(
                                    id=cas.id,
                                    sds_id=sds_id,
                                    sds_section8_dnel_dmel_material_id=cas.sds_section8_dnel_dmel_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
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
                    deleted_at=section9.deleted_at,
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
                    flash_point_inequality_sign=flash_point.flash_point_inequality_sign,
                    measurement_method=flash_point.measurement_method,
                    deleted_at=flash_point.deleted_at,
                )
                for i, product in enumerate(products)
                for flash_point in product.sds_section9_flash_point_list
            ],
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
                    boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,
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
                    law_id=section15.law_id,
                    regulation1_id=section15.regulation1_id,
                    regulation2_id=section15.regulation2_id,
                    regulation3_id=section15.regulation3_id,
                    regulation4_id=section15.regulation4_id,
                    regulation5_id=section15.regulation5_id,
                    applicable=section15.applicable,
                    deleted_at=section15.deleted_at,
                    material_list=[
                        schemas.SdsSection15MaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            sds_section15_id=material.sds_section15_id,
                            material_name=material.material_name,
                            deleted_at=material.deleted_at,
                            cas_list=[
                                schemas.SdsSection15CasUpdate(
                                    id=cas.id,
                                    sds_id=sds_id,
                                    sds_section15_material_id=cas.sds_section15_material_id,
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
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


@router.get("/{company_id}/sds/{sds_id}/pdf", response_model=schemas.Company)
def get_company_sds_pdf(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        # 指定したファイルがDBになければエラー
        sds = crud.sds.get_sds(db, uuid=sds_id,)
        if sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        filepath = f"sds/{company_id}/{sds.timestamp}.{sds.replaced_name}"

        # Cloud Storageから署名付きURLを取得
        content = crud.crud_storage.get_file(filepath=filepath)

        res = jsonable_encoder({"data": base64.b64encode(content), })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/{company_id}/sdses", response_model=schemas.Company)
def get_company_sdses(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    keywordList: List[str] = Query(default=[]),
    status_id_list: List[int] = Query(default=[]),
    limit: int = Query(default=LIMIT),
    page: int = Query(default=0),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        if len(status_id_list) == 0:
            status_id_list = StatusId.to_list()
        keywordList = [re.escape(k.lower()) for k in keywordList]

        sdses = crud.sds.get_sdses(
            db,
            company_id=company_id,
            status_id_list=status_id_list,
            limit=limit,
            skip=page * limit,
            keywordList=keywordList,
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
            has_assistant_log=False,
            has_assistant_log_cross_check=False,
            has_assistant_cannot_assort=True,
            has_sds_type=False,
        )

        # 2023-11-08暫定処理追加 レスポンススキーマで管理したい
        for sds in sdses:
            if sds.created_user:
                sds.created_user.hashed_password = ""

            if sds.updated_user:
                sds.updated_user.hashed_password = ""

        res = jsonable_encoder({"sdses": sdses, })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/{company_id}/sdses/count", response_model=schemas.Company)
def get_company_sdses_count(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    keywordList: List[str] = Query(default=[]),
    status_id_list: List[int] = Query(default=[]),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        if len(status_id_list) == 0:
            status_id_list = StatusId.to_list()

        keywordList = [re.escape(k.lower()) for k in keywordList]

        count = crud.sds.count_sdses(
            db,
            company_id=company_id,
            status_id_list=status_id_list,
            keywordList=keywordList,
        )

        res = jsonable_encoder({"total": count, })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


def request_export(url: str, sds_uuid_list: Optional[List[str]]):
    res = requests.get(url, params=jsonable_encoder({"sds_uuid_list": sds_uuid_list}))

    return res


@router.get("/{company_id}/sdses/export", response_model=GetSdsExport)
async def get_sds_export(
    *,
    background_tasks: BackgroundTasks,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    keyword: Optional[list[str]] = Query(default=[StatusId.PROCESSED]),
    status_id_list: Optional[List[int]] = Query(default=[StatusId.PROCESSED]),
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
    sds_uuid_list: Optional[List[str]] = Query(default=None)
) -> Any:
    try:
        if sds_uuid_list is not None:
            sds_list = crud.sds.get_sdses_by_uuid(db=db, uuid_list=sds_uuid_list)
            # 分析完了,編集中,完了のみエクスポート可
            is_exportable = True
            for sds in sds_list:
                if sds.status_id not in {
                    StatusId.SECOND_CHECK_DONE,
                    StatusId.PROCESSED,
                    StatusId.COMPLETED,
                }:
                    is_exportable = False
                    break
            if not is_exportable:
                return JSONResponse(content={"detail": "分析完了していないデータはエクスポートできません"}, status_code=400)

        if status_id_list is None:
            status_id_list = [StatusId.PROCESSED]
        if current_user.company_id != company_id:
            return JSONResponse(status_code=400, content="Bad Request",)

        background_tasks.add_task(
            request_export,
            f"{settings.SDS_GOLANG_API}/companies/{company_id}/users/{current_user.uuid}/export",
            sds_uuid_list
        )

        res = jsonable_encoder(GetSdsExport(sdses=[]))
        return JSONResponse(status_code=200, content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/{company_id}/sdses/{sds_id}", response_model=GetSdsSds)
def get_company_sds(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_id: str = "",
    company=Depends(deps.is_company_user),
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        sds = crud.sds.get_sds(
            db,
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
            has_assistant_log_cross_check=True,
            has_assistant_cannot_assort=False,
            has_sds_type=False,
        )
        if sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 自分以外の企業のデータを閲覧しようとしたらエラーを出す
        if current_user.company_id != sds.company_id:
            return JSONResponse(status_code=400, content="Bad Request",)

        sds.assistant_logs = []

        # 2023-11-08暫定処理追加 レスポンススキーマで管理したい
        if sds.created_user:
            sds.created_user.hashed_password = ""

        if sds.updated_user:
            sds.updated_user.hashed_password = ""

        res = jsonable_encoder({"sds": sds, })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
