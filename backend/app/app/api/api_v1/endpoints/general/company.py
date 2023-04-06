import base64
import datetime
import os
import re
import time
import traceback
import uuid
from tempfile import TemporaryDirectory
from typing import Any, List, Optional

from app import crud, schemas
from app.api import deps
from app.constant.constant import (
    EXCEL_BLUE,
    EXCEL_BRIGHT_YELLOW,
    EXCEL_GRAY,
    EXCEL_GREEN,
    EXCEL_RED,
    EXCEL_YELLOW,
    LIMIT,
)
from app.constant.enum import LanguageId, PlanId, RoleId, StatusId
from app.core.config import settings
from app.crud.crud_stripe import (
    stripe_billing_portal_session_create,
    stripe_customer_create,
    stripe_payment_method_delete,
    stripe_payment_method_index,
    stripe_promotion_index,
    stripe_subscription_delete,
    stripe_subscription_schedule_create,
    stripe_subscription_schedule_show,
    stripe_subscription_schedule_update,
    stripe_subscription_show,
)
from app.libs.query import generateRegexQuery
from app.models.user import User
from app.plugin.aws import send_email
from app.plugin.openpyxl import (
    parseSdsSection0,
    parseSdsSection1,
    parseSdsSection2,
    parseSdsSection3,
    parseSdsSection8Acgih,
    parseSdsSection8DnelDmel,
    parseSdsSection8Jsoh,
    parseSdsSection8SkinProtection,
    parseSdsSection9,
    parseSdsSection14,
    write_list_2d,
)
from app.plugin.slack import sendSlackNotification
from app.schemas.company import CompanyCreate, CompanyUpdate
from app.schemas.sds import SdsCreate, SdsUpdate
from app.schemas.sds_product import SdsProductUpdate
from app.schemas.sds_section1 import (
    SdsSection1ImporterUpdate,
    SdsSection1ManufacturerUpdate,
)
from app.schemas.sds_section2_ghs import (
    SdsSection2GhsCreate,
    SdsSection2GhsReproductiveToxicityUpdate,
    SdsSection2GhsToxicityRepeatedExposureUpdate,
    SdsSection2GhsToxicitySingleExposureUpdate,
    SdsSection2GhsUpdate,
)
from app.schemas.sds_section2_label import (
    SdsSection2LabelCreate,
    SdsSection2LabelUpdate,
)
from app.schemas.sds_section3 import SdsSection3CasUpdate, SdsSection3Update
from app.schemas.sds_section8 import (
    SdsSection8ACGIHCasUpdate,
    SdsSection8ACGIHMaterialUpdate,
    SdsSection8ACGIHUpdate,
    SdsSection8DNELDMELCasUpdate,
    SdsSection8DNELDMELMaterialUpdate,
    SdsSection8DNELDMELUpdate,
    SdsSection8JSOHCasUpdate,
    SdsSection8JSOHMaterialUpdate,
    SdsSection8JSOHUpdate,
    SdsSection8Update,
)
from app.schemas.sds_section9 import SdsSection9Update
from app.schemas.sds_section14 import SdsSection14Create, SdsSection14Update
from app.schemas.sds_type import SdsTypeCreate
from app.schemas.user import UserCreate
from app.schemas.whitelist_ip import WhitelistIpCreate
from app.utils import generate_password_reset_token
from fastapi import (
    APIRouter,
    BackgroundTasks,
    Body,
    Depends,
    Form,
    HTTPException,
    Path,
    Query,
)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic.networks import EmailStr, IPvAnyAddress
from pydantic import BaseModel
from sqlalchemy.orm import Session
from openpyxl import load_workbook
from openpyxl.styles import PatternFill
from openpyxl.styles.alignment import Alignment
from openpyxl.styles.borders import Border, Side
from openpyxl.styles.fonts import Font
from pydantic import BaseModel
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

router = APIRouter()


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


class SdsUpdateBodyProduct(BaseModel):
    name: str
    sds_section3_list: List[SdsUpdateBodySection3]
    sds_section8_acgih_list: List[SdsUpdateBodySection8ACGIH]
    sds_section8_dnel_dmel_list: List[SdsUpdateBodySection8DNELDMEL]
    sds_section8_jsoh_list: List[SdsUpdateBodySection8JSOH]
    sds_section9_list: List[SdsUpdateBodySection9]
    importers: List[SdsUpdateBodyImporter]
    manufacturers: List[SdsUpdateBodyManufacturer]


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
    category_concentration: str
    category_dust: str
    category_dust_respirable: str
    ppm: str
    amount: str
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


class GetSdsSdsProductSection3(BaseModel):
    id: int
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    sds_id: str
    sds_product_id: str
    sds_section3_cas_list: List[GetSdsSdsProductSection3Cas]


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


class GetSdsSdsProduct(BaseModel):
    id: int
    name: str
    sds_id: str
    sds_section3_list: List[GetSdsSdsProductSection3]
    sds_section9_list: List[GetSdsSdsProductSection9]
    sds_section1_importers: List[GetSdsSdsProductSection1Importer]
    sds_section1_manufacturer: List[GetSdsSdsProductSection1Manufacturer]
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


class GetSdsSds(BaseModel):
    id: int
    uuid: str
    name: str
    company_name: str
    note: str
    status_id: int
    timestamp: int
    updated_by: str
    company_id: str
    published_at: Optional[datetime.datetime]
    revised_at: Optional[datetime.datetime]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    deleted_at: Optional[datetime.datetime]
    sds_section2_ghs: GetSdsSdsSection2Ghs
    sds_section2_label: GetSdsSdsSection2Label
    sds_section2_ghs_reproductive_toxicities: List[
        GetSdsSdsSection2GhsReproductiveToxicity
    ]
    sds_section2_ghs_toxicity_single_exposures: List[
        GetSdsSdsSection2GhsToxicitySingleExposure
    ]
    sds_section2_ghs_toxicity_repeated_exposures: List[
        GetSdsSdsSection2GhsToxicityRepeatedExposure
    ]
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
        company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )

        res = jsonable_encoder(company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.get(
    "/{company_id}/payment/methods",
    response_model=GetPaymentMethods,
)
def get_company_payment_methods(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
):
    try:
        company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )
        if company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        customer = stripe_payment_method_index(
            customer_id=company.customer_id,
        )

        res = jsonable_encoder(customer)
        return JSONResponse(content=res)
    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=500,
            detail="Server error",
        )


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
        company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )
        if company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        session = stripe_billing_portal_session_create(
            customer_id=company.customer_id, return_url=url
        )

        res = jsonable_encoder(session)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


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
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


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
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.get("/{company_id}/subscription", response_model=schemas.Company)
def get_company_subscription(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )
        if company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        # サブスクリプションデータを取得
        subscription = stripe_subscription_show(
            subscription_id=company.subscription_id,
        )

        res = jsonable_encoder(subscription)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.post("/", response_model=schemas.Company)
def create_company_with_user(
    *,
    db: Session = Depends(deps.get_db),
    first_name: str = Body(...),
    last_name: str = Body(...),
    middle_name: str = Body(...),
    password: str = Body(...),
    company_name: str = Body(...),
    email: EmailStr = Body(...),
    department: str = Body(...),
    position: str = Body(...),
    phone: str = Body(...),
) -> Any:
    try:
        user = crud.user.get_by_email(db, email=email)
        if user:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        company_id = str(uuid.uuid4())
        user_id = str(uuid.uuid4())
        customer = stripe_customer_create(
            company_id=company_id,
            company_name=company_name,
            email=email,
        )

        obj_in_company = CompanyCreate(
            uuid=company_id,
            name=company_name,
            phone="",
            customer_id=customer["id"],
            subscription_id="",
            next_paid_at=None,
            plan_id=PlanId.FREE,
            renewed_at=None,
            subscribed_at=None,
        )
        obj_in_user = UserCreate(
            uuid=user_id,
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            email=email,
            company_id=company_id,
            password=password,
            is_active=True,
            role_id=RoleId.DEFAULT,
            phone=phone,
            position=position,
            department=department,
        )
        company = crud.company.create_with_user(
            db,
            obj_in_company=obj_in_company,
            obj_in_user=obj_in_user,
        )

        res = jsonable_encoder(company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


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
            raise HTTPException(
                status_code=400,
                detail="The user with this username already exists in the system.",
            )
        user_id = str(uuid.uuid4())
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
            password=str(uuid.uuid4()),
            is_active=True,
            role_id=RoleId.DEFAULT,
        )
        user = crud.user.create(db, obj_in=user_in)

        password_reset_token = generate_password_reset_token(email=email)

        send_email(
            toList=[email],
            subject=f"[ケミカンSDS-OCR]{current_user.last_name}様からケミカンSDS-OCRに招待されています",  # noqa
            content=f"""
お世話になります。
ケミカンSDS-OCRです。

ケミカンSDS-OCRは、SDSをアップロードするだけで、AI-OCRが自動でスキャンしデータ化するサービスです。

下記URLからパスワードを変更の上ご利用ください。
パスワード変更画面はこちらです。
{settings.API_SERVER_HOST}/#/reset-password?token={password_reset_token}

ぜひご利用ください。

===================================
株式会社Good Moneyger（グッドマネージャー）
〒104-0045
東京都中央区築地 3-7-1
===================================
            """,
        )

        company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"新規ユーザーが追加されました\n企業名: {company.name}\n氏名: {last_name + middle_name + first_name}\nEmail: {email}\n部署名: {department}\n役職: {position}\n電話番号: {phone}",  # noqa
        )
        return user

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.put(
    "/{company_id}",
    response_model=schemas.Company,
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
        prev_company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )
        # DBに存在しなければエラー
        if prev_company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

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
            db,
            db_obj=prev_company,
            obj_in=obj_in_company,
        )
        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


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
            raise HTTPException(
                status_code=400,
                detail="このIPアドレスは既に登録されています。",
            )
        elif (
            client_ip != ip_address.exploded
            and len(
                crud.whitelist_ip.get_multi_by_company_id(company_id=company_id, db=db)
            )
            == 0
        ):
            raise HTTPException(
                status_code=400,
                detail="最初に登録するIPアドレスは、現在のIPアドレスと同じにしてください。",
            )
        whitelist_ip_in = WhitelistIpCreate(
            ip_address=ip_address.exploded,
            company_id=company_id,
            name=name,
        )
        whitelist_ip = crud.whitelist_ip.create(db, obj_in=whitelist_ip_in)

        return whitelist_ip

    except HTTPException as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail=e.detail,
        )
    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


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
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        user = crud.user.delete(db, email=email)

        company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"ユーザーが削除されました\n企業名: {company.name}\n氏名: {user.last_name + user.middle_name + user.first_name}\nEmail: {user.email}",  # noqa
        )
        return user

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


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
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        whitelist_ip = crud.whitelist_ip.delete(
            db, company_id=company_id, ip_address=ip_address
        )
        return whitelist_ip

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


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
        prev_company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )
        if prev_company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        if prev_company.plan_id != PlanId.FREE:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        prev_plan_id = prev_company.plan_id

        obj_in_subscription_schedule = dict(
            customer=customer_id,
            end_behavior="release",
            start_date=int(time.time()),
            phases=[
                {
                    "items": [
                        {
                            "price": PlanId(plan_id).to_price_id(),
                            "quantity": 1,
                        },
                    ],
                    "iterations": settings.STRIPE_SUBSCRIPTION_ITERATION,
                },
            ],
            metadata={
                "company_id": company_id,
            },
            default_settings={
                "description": description,
            },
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
            obj_in_subscription_schedule,
        )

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
            db,
            db_obj=prev_company,
            obj_in=obj_in_company,
        )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_PLAN,
            text=f"契約プランが変更されました\n企業名: {next_company.name}\n元契約プラン: {PlanId(prev_plan_id).to_string()}\n新契約プラン: {PlanId(next_company.plan_id).to_string()}\n契約日: {next_company.subscribed_at.strftime('%Y年%m月%d日 %H時%M分')}\n更新日: {next_company.renewed_at.strftime('%Y年%m月%d日 %H時%M分')}\nStripe: https://dashboard.stripe.com/{'' if settings.ENV=='prod' else 'test/'}customers/{next_company.customer_id}",  # noqa
        )

        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.put(
    "/{company_id}/subscription/schedule",
    response_model=schemas.Company,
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
        prev_company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )
        # DBに存在しなければエラー
        if prev_company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        # 購読してなければエラー
        if prev_company.subscription_id == "":
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        # 同じプランでリクエストをしようとするとエラーにする
        if prev_company.plan_id == plan_id:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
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
                db,
                db_obj=prev_company,
                obj_in=obj_in_company,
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
            next_company = crud.company.get_by_uuid(
                db=db,
                uuid=company_id,
            )

            sendSlackNotification(
                url=settings.SLACK_WEBHOOK_URL_PLAN,
                text=f"契約プランが変更されました(ダウングレード)\n企業名: {next_company.name}\n元契約プラン: {PlanId(prev_plan_id).to_string()}\n新契約プラン: {PlanId(next_company.plan_id).to_string()}\n契約日: {next_company.subscribed_at.strftime('%Y年%m月%d日 %H時%M分')}\n更新日: {next_company.renewed_at.strftime('%Y年%m月%d日 %H時%M分')}\nStripe: https://dashboard.stripe.com/{'' if settings.ENV=='prod' else 'test/'}customers/{next_company.customer_id}",  # noqa
            )

        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.delete(
    "/{company_id}",
    response_model=schemas.Stripe,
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
        prev_company = crud.company.get_by_uuid(
            db=db,
            uuid=company_id,
        )
        # DBに存在しなければエラー
        if prev_company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        # 有料アカウントならエラー
        if prev_company.plan_id >= PlanId.STARTER:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        if prev_company.subscription_id != "":
            stripe_subscription_delete(
                subscription_id=prev_company.subscription_id,
            )

        payments = stripe_payment_method_index(customer_id=prev_company.customer_id)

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
            db,
            company_id=prev_company.uuid,
        )
        # comanyに登録されたホワイトリストIPアドレスを削除する
        crud.whitelist_ip.delete_company_whitelist_ips(
            db,
            company_id=prev_company.uuid,
        )

        next_company = crud.company.update(
            db,
            db_obj=prev_company,
            obj_in=obj_in_company,
        )

        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.post("/{company_id}/analisys", response_model=schemas.Company)
async def post_sdses(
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
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        obj_in_list: list[SdsCreate] = []
        for sds in sds_list:
            # アップロードするデータを初期化
            filename: str = sds.filename
            sds_uuid: str = sds.sds_uuid
            timestamp: int = sds.timestamp
            note: str = sds.note

            # DBに保存
            sds = SdsCreate(
                uuid=sds_uuid,
                company_id=company_id,
                deleted_at=None,
                name=filename,
                timestamp=timestamp,
                updated_by=current_user.uuid,
                published_at=None,
                revised_at=None,
                status_id=StatusId.ASSORT,
                note=note,
                sds_products=[],
                sds_section2_label=SdsSection2LabelCreate(
                    sds_id=sds_uuid,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    corrosion=False,
                    toxic=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="",
                ),
                sds_section2_ghs_reproductive_toxicities=[],
                sds_section2_ghs_toxicity_repeated_exposures=[],
                sds_section2_ghs_toxicity_single_exposures=[],
                sds_section2_ghs=SdsSection2GhsCreate(
                    sds_id=sds_uuid,
                    deleted_at=None,
                    explosives="",
                    flammable_gases="",
                    aerosols="",
                    oxidizing_gases="",
                    gases_under_pressure="",
                    flammable_liquids="",
                    flammable_solids="",
                    self_reactive="",
                    pyrophoric_liquids="",
                    pyrophoric_solids="",
                    self_heating="",
                    substances_and_mixtures="",
                    oxidizing_liquids="",
                    oxidizing_solids="",
                    organic_peroxides="",
                    corrosive_to_metals="",
                    desensitized_explosives="",
                    acute_toxicity_oral="",
                    acute_toxicity_dermal="",
                    acute_toxicity_inhalation_gases="",
                    acute_toxicity_inhalation_vapours="",
                    acute_toxicity_inhalation_dusts="",
                    acute_toxicity_inhalation_mists="",
                    skin_corrosion_irritation="",
                    serious_eye_damage_irritation="",
                    respiratory_sensitization="",
                    skin_sensitization="",
                    germ_cell_mutagenicity="",
                    carcinogenicity="",
                    aspiration_hazard="",
                    hazardous_to_the_aquatic_environment_acute="",
                    hazardous_to_the_aquatic_environment_long_term="",
                    hazardous_to_the_ozone_layer="",
                ),
                sds_section8_list=[],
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
        crud.sds.create_bulk(db=db, list_obj_in=obj_in_list)

        company = crud.company.get_by_uuid(db=db, uuid=company_id)
        if company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_SDS,
            text=f"SDSがアップロードされました\n企業名: {company.name}\n契約プラン: {PlanId(company.plan_id).to_string()}\nアップロードした件数: {len(sds_list)}件",  # noqa
        )

        return JSONResponse(content=jsonable_encoder({}))

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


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
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        res = []
        for sds in sds_list:
            metadata = {
                "x-goog-meta-sds_uuid": sds.sds_uuid,
                "x-goog-meta-timestamp": str(sds.timestamp),
                "x-goog-meta-company_id": company_id,
            }
            gcs_signed_url = crud.crud_storage.put_signed_url(
                metadata=metadata,
                filepath=f"sds/{company_id}/{sds.upload_filename}",
                filename=f"{sds.upload_filename}",
            )
            sds.gcs_signed_url = gcs_signed_url
            res.append(sds)
        return res

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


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
        sdses = crud.sds.get_sdses_by_uuid(
            db=db,
            uuid_list=sds_uuid_list,
        )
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
            db=db,
            uuid_list=sds_uuid_list,
            company_id=company_id,
            deleted_at=datetime.datetime.now(),
        )
        res = jsonable_encoder(sdses)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        return JSONResponse(content="処理中にエラーが発生しました。時間を置いて再度実行してください。", status_code=400)


@router.put("/{company_id}/sdses/{sds_id}", response_model=schemas.Company)
async def update_sds(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    sds_id: str = "",
    note: str = Body(default=""),
    status_id: int = Body(default=0),
    company_name: str = Body(default=""),
    product_name: str = Body(default=""),
    data: str = Body(default=""),
    published_at: str = Body(default=None),
    revised_at: str = Body(default=None),
    bomb: bool = Body(default=False),
    fire: bool = Body(default=False),
    fire_circle: bool = Body(default=False),
    gas: bool = Body(default=False),
    corrosion: bool = Body(default=False),
    toxic: bool = Body(default=False),
    exclamation: bool = Body(default=False),
    health: bool = Body(default=False),
    environment: bool = Body(default=False),
    signal_words: str = Body(default=""),
    explosives: str = Body(default=""),
    flammable_gases: str = Body(default=""),
    aerosols: str = Body(default=""),
    oxidizing_gases: str = Body(default=""),
    gases_under_pressure: str = Body(default=""),
    flammable_liquids: str = Body(default=""),
    flammable_solids: str = Body(default=""),
    self_reactive: str = Body(default=""),
    pyrophoric_liquids: str = Body(default=""),
    pyrophoric_solids: str = Body(default=""),
    self_heating: str = Body(default=""),
    substances_and_mixtures: str = Body(default=""),
    oxidizing_liquids: str = Body(default=""),
    oxidizing_solids: str = Body(default=""),
    organic_peroxides: str = Body(default=""),
    corrosive_to_metals: str = Body(default=""),
    desensitized_explosives: str = Body(default=""),
    acute_toxicity_oral: str = Body(default=""),
    acute_toxicity_dermal: str = Body(default=""),
    acute_toxicity_inhalation_gases: str = Body(default=""),
    acute_toxicity_inhalation_vapours: str = Body(default=""),
    acute_toxicity_inhalation_dusts: str = Body(default=""),
    acute_toxicity_inhalation_mists: str = Body(default=""),
    skin_corrosion_irritation: str = Body(default=""),
    serious_eye_damage_irritation: str = Body(default=""),
    respiratory_sensitization: str = Body(default=""),
    skin_sensitization: str = Body(default=""),
    germ_cell_mutagenicity: str = Body(default=""),
    carcinogenicity: str = Body(default=""),
    aspiration_hazard: str = Body(default=""),
    hazardous_to_the_aquatic_environment_acute: str = Body(default=""),
    hazardous_to_the_aquatic_environment_long_term: str = Body(default=""),
    hazardous_to_the_ozone_layer: str = Body(default=""),
    un_number: str = Body(default=""),
    reproductive_toxicities: List[str] = Body(default=[]),
    specific_target_organ_toxicity_single_exposures: List[str] = Body(default=[]),
    specific_target_organ_toxicity_repeated_exposures: List[str] = Body(default=[]),
    sds_section8_list: List[str] = Body(default=[]),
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
        prev_sds = crud.sds.get_sds(db=db, uuid=sds_id)
        if prev_sds is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        if prev_sds.status_id <= StatusId.CROSSCHECKING:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        if status_id <= StatusId.CROSSCHECKING:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        # Admin用のデータは隠す
        prev_sds.assistant_logs = []

        # DBに保存
        obj_in = SdsUpdate(
            uuid=prev_sds.uuid,
            company_id=prev_sds.company_id,
            deleted_at=None,
            company_name=company_name,
            name=prev_sds.name,
            timestamp=prev_sds.timestamp,
            updated_by=current_user.uuid,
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
                                    cas_number=cas.cas_number,
                                    deleted_at=None,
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
            sds_section2_label=SdsSection2LabelUpdate(
                sds_id=prev_sds.uuid,
                bomb=bomb,
                fire=fire,
                fire_circle=fire_circle,
                gas=gas,
                corrosion=corrosion,
                toxic=toxic,
                exclamation=exclamation,
                health=health,
                environment=environment,
                signal_words=signal_words,
                deleted_at=None,
            ),
            sds_section2_ghs=SdsSection2GhsUpdate(
                sds_id=sds_id,
                deleted_at=None,
                explosives=explosives,
                flammable_gases=flammable_gases,
                aerosols=aerosols,
                oxidizing_gases=oxidizing_gases,
                gases_under_pressure=gases_under_pressure,
                flammable_liquids=flammable_liquids,
                flammable_solids=flammable_solids,
                self_reactive=self_reactive,
                pyrophoric_liquids=pyrophoric_liquids,
                pyrophoric_solids=pyrophoric_solids,
                self_heating=self_heating,
                substances_and_mixtures=substances_and_mixtures,
                oxidizing_liquids=oxidizing_liquids,
                oxidizing_solids=oxidizing_solids,
                organic_peroxides=organic_peroxides,
                corrosive_to_metals=corrosive_to_metals,
                desensitized_explosives=desensitized_explosives,
                acute_toxicity_oral=acute_toxicity_oral,
                acute_toxicity_dermal=acute_toxicity_dermal,
                acute_toxicity_inhalation_gases=acute_toxicity_inhalation_gases,
                acute_toxicity_inhalation_vapours=acute_toxicity_inhalation_vapours,
                acute_toxicity_inhalation_dusts=acute_toxicity_inhalation_dusts,
                acute_toxicity_inhalation_mists=acute_toxicity_inhalation_mists,
                skin_corrosion_irritation=skin_corrosion_irritation,
                serious_eye_damage_irritation=serious_eye_damage_irritation,
                respiratory_sensitization=respiratory_sensitization,
                skin_sensitization=skin_sensitization,
                germ_cell_mutagenicity=germ_cell_mutagenicity,
                carcinogenicity=carcinogenicity,
                aspiration_hazard=aspiration_hazard,
                hazardous_to_the_aquatic_environment_acute=hazardous_to_the_aquatic_environment_acute,
                hazardous_to_the_aquatic_environment_long_term=hazardous_to_the_aquatic_environment_long_term,
                hazardous_to_the_ozone_layer=hazardous_to_the_ozone_layer,
            ),
            sds_section2_ghs_reproductive_toxicities=[
                SdsSection2GhsReproductiveToxicityUpdate(text=text, sds_id=sds_id)
                for text in reproductive_toxicities
            ],
            sds_section2_ghs_toxicity_single_exposures=[
                SdsSection2GhsToxicitySingleExposureUpdate(text=text, sds_id=sds_id)
                for text in specific_target_organ_toxicity_single_exposures
            ],
            sds_section2_ghs_toxicity_repeated_exposures=[
                SdsSection2GhsToxicityRepeatedExposureUpdate(text=text, sds_id=sds_id)
                for text in specific_target_organ_toxicity_repeated_exposures
            ],
            sds_section8_list=[
                SdsSection8Update(
                    skin_protection=skin_protection,
                )
                for skin_protection in sds_section8_list
            ],
            sds_section14=SdsSection14Update(
                sds_id=sds_id,
                un_number=un_number,
                deleted_at=None,
            ),
        )
        crud.sds.update(db=db, db_obj=prev_sds, obj_in=obj_in)

        return JSONResponse(content=jsonable_encoder({}))

    except Exception as e:
        print(e)
        print(traceback.format_exc())
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.get("/{company_id}/sds/{uuid}", response_model=schemas.Company)
def get_company_sds_data(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    uuid: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        # 指定したファイルがDBになければエラー
        sds = crud.sds.get_sds(
            db,
            uuid=uuid,
        )
        if sds is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        filepath = f"sds/{company_id}/{sds.timestamp}.{sds.name}"
        filename = f"{sds.timestamp}.{sds.name}"

        # Cloud Storageから署名付きURLを取得
        content = crud.crud_storage.get_file(filepath=filepath, filename=filename)

        res = jsonable_encoder(
            {
                "data": base64.b64encode(content),
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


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
        query = generateRegexQuery(keywordList)

        sdses = crud.sds.get_sdses(
            db,
            company_id=company_id,
            status_id_list=status_id_list,
            limit=limit,
            skip=page * limit,
            query=query,
        )
        for i in range(len(sdses)):
            sdses[i].sds_section2_ghs_reproductive_toxicities = []
            sdses[i].sds_section2_ghs_toxicity_repeated_exposures = []
            sdses[i].sds_section2_ghs_toxicity_single_exposures = []
            sdses[i].sds_section2_ghs = None
            sdses[i].sds_section2_label = None
            sdses[i].sds_section14 = None
            sdses[i].assistant_logs = []
            sdses[i].assistant_log_cross_checks = []
            sdses[i].sds_type = None

        res = jsonable_encoder(
            {
                "sdses": sdses,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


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
        query = generateRegexQuery(keywordList)

        count = crud.sds.count_sdses(
            db, company_id=company_id, status_id_list=status_id_list, query=query
        )

        res = jsonable_encoder(
            {
                "total": count,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


def export_task(
    current_user: User,
    company_id: str,
    db: Session = Depends(deps.get_db),
    keyword: Optional[list[str]] = Query(default=[StatusId.PROCESSED]),
    status_id_list: Optional[List[int]] = Query(default=[StatusId.PROCESSED]),
) -> None:
    try:
        total = crud.sds.count_sdses(
            db,
            company_id=company_id,
            status_id_list=status_id_list,
        )

        wb = load_workbook("./export.xlsx")
        wb_section0 = wb["0 - その他"]
        wb_section1 = wb["第1章 - Section 1"]
        wb_section2 = wb["第2章 - Section 2"]
        wb_section3 = wb["第3章 - Section 3"]
        wb_section8_acgih = wb["第8章 - Section 8 (ACGIH)"]
        wb_section8_dnel_dmel = wb["第8章 - Section 8 (DNEL)"]
        wb_section8_jsoh = wb["第8章 - Section 8 (日本産業衛生学会)"]
        wb_section8_skin_protection = wb["第8章 - Section 8（保護具）"]
        wb_section9 = wb["第9章 - Section 9"]
        wb_section14 = wb["第14章 - Section 14"]

        max_row_wb_section0 = 5
        max_row_wb_section1 = 5
        max_row_wb_section2 = 5
        max_row_wb_section3 = 5
        max_row_wb_section8_acgih = 5
        max_row_wb_section8_dnel_dmel = 5
        max_row_wb_section8_jsoh = 5
        max_row_wb_section8_skin_protection = 5
        max_row_wb_section9 = 5
        max_row_wb_section14 = 5

        for page in range((total // LIMIT) + 1):
            sdses = crud.sds.get_sdses(
                db,
                company_id=company_id,
                status_id_list=status_id_list,
                limit=LIMIT,
                skip=page * LIMIT,
                show_deleted_sds=False,
            )

            section0 = parseSdsSection0(
                sdses,
                start_row=max_row_wb_section0 - 5,
                start_serial_number=page * LIMIT,
            )

            section1 = parseSdsSection1(
                sdses,
                start_row=max_row_wb_section1 - 5,
                start_serial_number=page * LIMIT,
            )
            section2 = parseSdsSection2(
                sdses,
                start_row=max_row_wb_section2 - 5,
                start_serial_number=page * LIMIT,
            )
            section3 = parseSdsSection3(
                sdses,
                start_row=max_row_wb_section3 - 5,
                start_serial_number=page * LIMIT,
            )
            section8_acgih = parseSdsSection8Acgih(
                sdses,
                start_row=max_row_wb_section8_acgih - 5,
                start_serial_number=page * LIMIT,
            )
            section8_dnel_dmel = parseSdsSection8DnelDmel(
                sdses,
                start_row=max_row_wb_section8_dnel_dmel - 5,
                start_serial_number=page * LIMIT,
            )
            section8_jsoh = parseSdsSection8Jsoh(
                sdses,
                start_row=max_row_wb_section8_jsoh - 5,
                start_serial_number=page * LIMIT,
            )
            section8_skin_protection = parseSdsSection8SkinProtection(
                sdses,
                start_row=max_row_wb_section8_skin_protection - 5,
                start_serial_number=page * LIMIT,
            )
            section9 = parseSdsSection9(
                sdses,
                start_row=max_row_wb_section9 - 5,
                start_serial_number=page * LIMIT,
            )
            section14 = parseSdsSection14(
                sdses,
                start_row=max_row_wb_section14 - 5,
                start_serial_number=page * LIMIT,
            )

            write_list_2d(wb_section0, section0, max_row_wb_section0, 1)
            write_list_2d(wb_section1, section1, max_row_wb_section1, 1)
            write_list_2d(wb_section2, section2, max_row_wb_section2, 1)
            write_list_2d(wb_section3, section3, max_row_wb_section3, 1)
            write_list_2d(
                wb_section8_acgih, section8_acgih, max_row_wb_section8_acgih, 1
            )
            write_list_2d(
                wb_section8_dnel_dmel,
                section8_dnel_dmel,
                max_row_wb_section8_dnel_dmel,
                1,
            )
            write_list_2d(wb_section8_jsoh, section8_jsoh, max_row_wb_section8_jsoh, 1)
            write_list_2d(
                wb_section8_skin_protection,
                section8_skin_protection,
                max_row_wb_section8_skin_protection,
                1,
            )
            write_list_2d(wb_section9, section9, max_row_wb_section9, 1)
            write_list_2d(wb_section14, section14, max_row_wb_section14, 1)

            max_row_wb_section0 += len(section0)
            max_row_wb_section1 += len(section1)
            max_row_wb_section2 += len(section2)
            max_row_wb_section3 += len(section3)
            max_row_wb_section8_acgih += len(section8_acgih)
            max_row_wb_section8_dnel_dmel += len(section8_dnel_dmel)
            max_row_wb_section8_jsoh += len(section8_jsoh)
            max_row_wb_section8_skin_protection += len(section8_skin_protection)
            max_row_wb_section9 += len(section9)
            max_row_wb_section14 += len(section14)

            border = Side(style="thin", color="000000")
            border_aro = Border(top=border, bottom=border, left=border, right=border)
            font = Font(size=9)
            right_alignment = Alignment(horizontal="right", vertical="center")
            center_alignment = Alignment(horizontal="center", vertical="center")

            wb_section0.row_dimensions[3].height = 200
            for i, row in enumerate(wb_section0):
                for j, cell in enumerate(row):
                    if cell.value == "":
                        cell.value = "-"

                    if i <= 3 and j <= 5:
                        wb_section0[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i <= 3 and j == 6:
                        wb_section0[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GREEN
                        )
                    if i <= 3 and j >= 7 and j <= 8:
                        wb_section0[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GRAY
                        )
                    if i >= 4:
                        wb_section0.row_dimensions[i + 1].height = 20
                        cell.border = border_aro
                        cell.font = font
                        if cell.value == "-":
                            cell.alignment = center_alignment
                        else:
                            cell.alignment = right_alignment

                        if j == 5 and cell.value == "5年経過":
                            wb_section0[cell.coordinate].fill = PatternFill(
                                patternType="solid", fgColor=EXCEL_RED
                            )
                    if i >= 4 and j <= 1:
                        cell.number_format = "#,##0"

            wb_section1.row_dimensions[3].height = 200
            for i, row in enumerate(wb_section1):
                for j, cell in enumerate(row):
                    if cell.value == "":
                        cell.value = "-"

                    if i <= 3 and j <= 5:
                        wb_section1[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i <= 3 and j >= 6:
                        wb_section1[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GREEN
                        )
                    if i >= 4:
                        wb_section1.row_dimensions[i + 1].height = 20
                        cell.border = border_aro
                        cell.font = font
                        if cell.value == "-":
                            cell.alignment = center_alignment
                        else:
                            cell.alignment = right_alignment

                        if j == 5 and cell.value == "5年経過":
                            wb_section1[cell.coordinate].fill = PatternFill(
                                patternType="solid", fgColor=EXCEL_RED
                            )
                    if i >= 4 and j <= 1:
                        cell.number_format = "#,##0"

            wb_section2.row_dimensions[3].height = 200
            for i, row in enumerate(wb_section2):
                for j, cell in enumerate(row):
                    if cell.value == "":
                        cell.value = "-"

                    if i <= 3 and j <= 5:
                        wb_section2[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i <= 3 and j == 6:
                        wb_section2[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GREEN
                        )
                    if i <= 3 and j >= 7:
                        wb_section2[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i >= 1 and i <= 3 and j >= 17 and j <= 33:
                        wb_section2[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GRAY
                        )
                    if i >= 1 and i <= 3 and j >= 146:
                        wb_section2[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GRAY
                        )
                    if i == 3 and j >= 46 and j <= 144:
                        wb_section2[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GRAY
                        )
                    if i >= 1 and i <= 3 and j == 16:
                        wb_section2[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BRIGHT_YELLOW
                        )
                    if i >= 4:
                        wb_section2.row_dimensions[i + 1].height = 20
                        cell.border = border_aro
                        cell.font = font
                        if cell.value == "-":
                            cell.alignment = center_alignment
                        else:
                            cell.alignment = right_alignment

                        if j == 5 and cell.value == "5年経過":
                            wb_section2[cell.coordinate].fill = PatternFill(
                                patternType="solid", fgColor=EXCEL_RED
                            )
                    if i >= 4 and j <= 1:
                        cell.number_format = "#,##0"

            wb_section3.row_dimensions[3].height = 200
            for i, row in enumerate(wb_section3):
                for j, cell in enumerate(row):
                    if cell.value == "":
                        cell.value = "-"

                    if i <= 3 and j <= 5:
                        wb_section3[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i <= 3 and j == 6:
                        wb_section3[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GREEN
                        )
                    if i <= 3 and j >= 7:
                        wb_section3[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_YELLOW
                        )
                    if i >= 4:
                        wb_section3.row_dimensions[i + 1].height = 20
                        cell.border = border_aro
                        cell.font = font
                        if cell.value == "-":
                            cell.alignment = center_alignment
                        else:
                            cell.alignment = right_alignment
                        if j == 5 and cell.value == "5年経過":
                            wb_section3[cell.coordinate].fill = PatternFill(
                                patternType="solid", fgColor=EXCEL_RED
                            )
                    if i >= 4 and j <= 1:
                        cell.number_format = "#,##0"

            wb_section8_acgih.row_dimensions[3].height = 200
            for i, row in enumerate(wb_section8_acgih):
                for j, cell in enumerate(row):
                    if cell.value == "":
                        cell.value = "-"

                    if i <= 3 and j <= 5:
                        wb_section8_acgih[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i <= 3 and j == 6:
                        wb_section8_acgih[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GREEN
                        )
                    if i >= 1 and i <= 3 and j >= 7 and j <= 17:
                        wb_section8_acgih[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_YELLOW
                        )
                    if i >= 1 and i <= 3 and j >= 18:
                        wb_section2[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i >= 4:
                        wb_section8_acgih.row_dimensions[i + 1].height = 20
                        cell.border = border_aro
                        cell.font = font
                        if cell.value == "-":
                            cell.alignment = center_alignment
                        else:
                            cell.alignment = right_alignment
                        if j == 5 and cell.value == "5年経過":
                            wb_section3[cell.coordinate].fill = PatternFill(
                                patternType="solid", fgColor=EXCEL_RED
                            )
                    if i >= 4 and j <= 1:
                        cell.number_format = "#,##0"

            wb_section8_dnel_dmel.row_dimensions[3].height = 200
            for i, row in enumerate(wb_section8_dnel_dmel):
                for j, cell in enumerate(row):
                    if cell.value == "":
                        cell.value = "-"

                    if i <= 3 and j <= 5:
                        wb_section8_dnel_dmel[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i <= 3 and j == 6:
                        wb_section8_dnel_dmel[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GREEN
                        )
                    if i >= 1 and i <= 3 and j >= 7 and j <= 17:
                        wb_section8_dnel_dmel[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_YELLOW
                        )
                    if i >= 1 and i <= 3 and j >= 18:
                        wb_section8_dnel_dmel[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GREEN
                        )
                    if i >= 4:
                        wb_section8_dnel_dmel.row_dimensions[i + 1].height = 20
                        cell.border = border_aro
                        cell.font = font
                        if cell.value == "-":
                            cell.alignment = center_alignment
                        else:
                            cell.alignment = right_alignment
                        if j == 5 and cell.value == "5年経過":
                            wb_section3[cell.coordinate].fill = PatternFill(
                                patternType="solid", fgColor=EXCEL_RED
                            )
                    if i >= 4 and j <= 1:
                        cell.number_format = "#,##0"

            wb_section8_jsoh.row_dimensions[3].height = 200
            for i, row in enumerate(wb_section8_jsoh):
                for j, cell in enumerate(row):
                    if cell.value == "":
                        cell.value = "-"

                    if i <= 3 and j <= 5:
                        wb_section8_jsoh[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i <= 3 and j == 6:
                        wb_section8_jsoh[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GREEN
                        )
                    if i >= 1 and i <= 3 and j >= 7 and j <= 17:
                        wb_section8_jsoh[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_YELLOW
                        )
                    if i >= 1 and i <= 3 and j >= 18:
                        wb_section8_jsoh[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BRIGHT_YELLOW
                        )
                    if i >= 4:
                        wb_section8_jsoh.row_dimensions[i + 1].height = 20
                        cell.border = border_aro
                        cell.font = font
                        if cell.value == "-":
                            cell.alignment = center_alignment
                        else:
                            cell.alignment = right_alignment
                        if j == 5 and cell.value == "5年経過":
                            wb_section3[cell.coordinate].fill = PatternFill(
                                patternType="solid", fgColor=EXCEL_RED
                            )
                    if i >= 4 and j <= 1:
                        cell.number_format = "#,##0"

            wb_section8_skin_protection.row_dimensions[3].height = 200
            for i, row in enumerate(wb_section8_skin_protection):
                for j, cell in enumerate(row):
                    if cell.value == "":
                        cell.value = "-"

                    if i <= 3 and j <= 5:
                        wb_section8_skin_protection[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i <= 3 and j == 6:
                        wb_section8_skin_protection[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GREEN
                        )
                    if i <= 3 and j >= 7:
                        wb_section8_skin_protection[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i >= 4:
                        wb_section8_skin_protection.row_dimensions[i + 1].height = 20
                        cell.border = border_aro
                        cell.font = font
                        if cell.value == "-":
                            cell.alignment = center_alignment
                        else:
                            cell.alignment = right_alignment
                        if j == 5 and cell.value == "5年経過":
                            wb_section3[cell.coordinate].fill = PatternFill(
                                patternType="solid", fgColor=EXCEL_RED
                            )
                    if i >= 4 and j <= 1:
                        cell.number_format = "#,##0"

            wb_section9.row_dimensions[3].height = 200
            for i, row in enumerate(wb_section9):
                for j, cell in enumerate(row):
                    if cell.value == "":
                        cell.value = "-"

                    if i <= 3 and j <= 5:
                        wb_section9[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i <= 3 and j == 6:
                        wb_section9[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GREEN
                        )
                    if i <= 3 and j >= 7:
                        wb_section9[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i >= 4:
                        wb_section9.row_dimensions[i + 1].height = 20
                        cell.border = border_aro
                        cell.font = font
                        if cell.value == "-":
                            cell.alignment = center_alignment
                        else:
                            cell.alignment = right_alignment
                        if j == 5 and cell.value == "5年経過":
                            wb_section9[cell.coordinate].fill = PatternFill(
                                patternType="solid", fgColor=EXCEL_RED
                            )

                    if i >= 4 and j <= 1:
                        cell.number_format = "#,##0"

            wb_section14.row_dimensions[3].height = 200
            for i, row in enumerate(wb_section14):
                for j, cell in enumerate(row):
                    if cell.value == "":
                        cell.value = "-"

                    if i <= 3 and j <= 5:
                        wb_section14[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_BLUE
                        )
                    if i <= 3 and j == 6:
                        wb_section14[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_GREEN
                        )
                    if i <= 3 and j >= 7:
                        wb_section14[cell.coordinate].fill = PatternFill(
                            patternType="solid", fgColor=EXCEL_YELLOW
                        )
                    if i >= 4:
                        wb_section14.row_dimensions[i + 1].height = 20
                        cell.border = border_aro
                        cell.font = font
                        if cell.value == "-":
                            cell.alignment = center_alignment
                        else:
                            cell.alignment = right_alignment
                        if j == 5 and cell.value == "5年経過":
                            wb_section14[cell.coordinate].fill = PatternFill(
                                patternType="solid", fgColor=EXCEL_RED
                            )
                    if i >= 4 and j <= 1:
                        cell.number_format = "#,##0"

        filename = ""
        file_path = ""
        with TemporaryDirectory() as tmpdir:
            wb.save(os.path.join(tmpdir, "export.xlsx"))

            with open(os.path.join(tmpdir, "export.xlsx"), mode="rb") as f:
                stream = f.read()
            filename = "SDS一覧"
            file_path = f"export/{company_id}/{filename}.xlsx"

            # ファイルをstorageにアップロード
            crud.crud_storage.upload(
                bucket=settings.GOOGLE_STORAGE_BUCKET,
                filebytes=stream,
                path=file_path,
                content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                metadata={
                    "filename": filename,
                    "company_id": company_id,
                },
            )

        # Cloud Storageから署名付きURLを取得
        url = crud.crud_storage.get_signed_url(
            filepath=file_path, filename=filename, expiration=120
        )

        send_email(
            toList=[current_user.email],
            subject=f"[ケミカンSDS-OCR]SDSデータのエクスポートが完了しました",  # noqa
            mime_type="html",
            content=f"""
いつもお世話になっております。<br>
ケミカンです。<br>
<br>
SDSデータのエクスポートが完了しました。<br>
<a href="{settings.ORIGIN_URL}/#/dashboard/sds/index?export=1&filename={filename}&bucket={settings.GOOGLE_STORAGE_BUCKET}&companyId={company_id}&{url.split('?')[-1]}">こちら</a>のリンクからダウンロードをお願いいたします。<br>
リンクの有効期限は2時間です。<br>
<br>
有効期限が切れた後は、ファイルは削除され、このリンクからアクセスできなくなります。<br>
<br>
このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
あらかじめご了承ください。<br>
<br>
株式会社Good Moneyger（グッドマネージャー）<br>
ケミカン運営事務局<br>
            """,
        )

    except Exception as e:
        print(e)
        print(traceback.format_exc())

        company = crud.company.get_by_uuid(db, uuid=company_id)
        company_name = ""
        if company:
            company_name = company.name

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_LOG,
            text=f"エクスポートに失敗しました\n企業名: {company_name}\n氏名: {current_user.first_name + current_user.last_name}\nEmail: {current_user.email}\nエラーログ:\n{traceback.format_exc()}",  # noqa
        )
        send_email(
            toList=[current_user.email],
            subject=f"[ケミカンSDS-OCR]SDSデータのエクスポートに失敗しました",  # noqa
            content=f"""
いつもお世話になっております。
ケミカンです。

SDSデータのエクスポートに失敗しました。
再度エクスポートをお試しいただくか、下記サポート窓口までご連絡ください。

このメールは ケミカン をご利用いただいているお客様に送信しています。
送信専用アドレスのため、ご返信いただいてもお返事ができません。
あらかじめご了承ください。

株式会社Good Moneyger（グッドマネージャー）
ケミカン運営事務局
            """,
        )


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
) -> Any:
    try:
        if status_id_list is None:
            status_id_list = [StatusId.PROCESSED]

        background_tasks.add_task(
            export_task,
            current_user,
            company_id,
            db,
            keyword,
            status_id_list,
        )

        res = jsonable_encoder(GetSdsExport(sdses=[]))
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        print(traceback.format_exc())
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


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
        sds = crud.sds.get_sds(db, uuid=sds_id)
        if sds is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        # 自分以外の企業のデータを閲覧しようとしたらエラーを出す
        if current_user.company_id != sds.company_id:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        sds.assistant_log_cross_checks = []
        sds.assistant_logs = []

        res = jsonable_encoder(
            {
                "sds": sds,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
