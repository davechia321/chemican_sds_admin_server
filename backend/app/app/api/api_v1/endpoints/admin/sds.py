import json
from datetime import date, datetime, timedelta
from typing import Any, List, Optional

from app import crud, schemas
from app.api import deps
from app.constant.constant import LIMIT
from app.constant.enum import RoleId, StatusId, UsedTokenType
from app.core.config import settings
from app.core.security import generate_jwt_token
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.plugin.slack import sendSlackNotification

from fastapi import APIRouter, Body, Depends, Form, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from google.cloud import tasks_v2

router = APIRouter()
cloud_logger = CloudLogger()


class GetSdses(schemas.base.BaseSchema):
    sdses: List[schemas.sds.SdsResponse]
    total: int


class UpdateAdminSdsByExcel(schemas.base.BaseSchema):
    sdses: schemas.sds.SdsResponse


class UpdateAdminSdsStartWork(schemas.base.BaseSchema):
    sds: schemas.sds.SdsResponse
    assistant_log: schemas.assistant_log.AssistantLogBase


class UpdateSdsStatusIdResponse(schemas.base.BaseSchema):
    sds: schemas.sds.SdsResponse


class DeleteSdsesResponse(schemas.base.BaseSchema):
    sdses: schemas.sds.SdsResponse


class UpdateSdsResponse(schemas.base.BaseSchema):
    sds: schemas.sds.SdsResponse


class GetSds(schemas.base.BaseSchema):
    sds: schemas.sds.SdsResponse


@router.get("", response_model=GetSdses)
async def get_sdses(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = Query(None),
    page: Optional[int] = Query(None),
    keyword_list: List[str] = Query(default=[]),
    status_id_list: Optional[List[int]] = Query(None),
    company_id: str = Query(default=""),
    show_deleted_sds: bool = Query(default=False),
    has_product: bool = Query(default=False),
    has_section1: bool = Query(default=False),
    has_section2: bool = Query(default=False),
    has_section3: bool = Query(default=False),
    has_section8: bool = Query(default=False),
    has_section8_acgih: bool = Query(default=False),
    has_section8_jsoh: bool = Query(default=False),
    has_section8_dnel_dmel: bool = Query(default=False),
    has_section9: bool = Query(default=False),
    has_section14: bool = Query(default=False),
    has_section15: bool = Query(default=False),
    has_assistant_log: bool = Query(default=False),
    has_assistant_log_cross_check: bool = Query(default=False),
    has_assistant_log_cannot_analysis: bool = Query(default=False),
    has_user_reanalysis_comment: bool = Query(default=False),
    has_sds_type: bool = Query(default=False),
    current_user: User = Depends(deps.is_assistant_and_more),
    okta_user=Depends(deps.get_okta_user),
) -> Any:
    try:
        if limit is None:
            limit = 15
        if page is None:
            page = 0
        if status_id_list is None:
            status_id_list = StatusId.to_list()
        is_supervisor_and_more = await deps.is_group_user(
            group_id_list=[
                *settings.OKTA_GROUP_ID_SUPERVISOR,
                *settings.OKTA_GROUP_ID_MANAGER,
                *settings.OKTA_GROUP_ID_ADMIN,
            ],
            user_id=okta_user.get("uid", "")
        )
        if is_supervisor_and_more is False:
            limit = 15
            page = 0

        sdses = crud.sds.get_sdses(
            db=db,
            skip=page * limit,
            limit=limit,
            status_id_list=status_id_list,
            show_deleted_sds=show_deleted_sds,
            keyword_list=keyword_list,
            company_id=company_id,
            has_product=has_product,
            has_section1=has_section1,
            has_section2=has_section2,
            has_section3=has_section3,
            has_section8=has_section8,
            has_section8_acgih=has_section8_acgih,
            has_section8_jsoh=has_section8_jsoh,
            has_section8_dnel_dmel=has_section8_dnel_dmel,
            has_section9=has_section9,
            has_section14=has_section14,
            has_section15=has_section15,
            has_assistant_log=has_assistant_log,
            has_assistant_log_cross_check=has_assistant_log_cross_check,
            has_assistant_log_cannot_analysis=has_assistant_log_cannot_analysis,
            has_user_reanalysis_comment=has_user_reanalysis_comment,
            has_sds_type=has_sds_type,
        )

        total = crud.sds.count_sdses(
            db=db,
            company_id=company_id,
            status_id_list=status_id_list,
            show_deleted_sds=show_deleted_sds,
            keyword_list=keyword_list,
        )

        return JSONResponse(content=jsonable_encoder({
            "sdses": sdses,
            "total": total,
        }))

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
            for sds in sdses[i * LIMIT: i * LIMIT + LIMIT]:
                user_name = f"{sds.assistant_logs[0].user.last_name} {sds.assistant_logs[0].user.first_name}" if len(sds.assistant_logs) > 0 else ''  # noqa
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
            has_assistant_log_cannot_analysis=True,
            has_assistant_log_reanalysis=True,
            has_user_reanalysis_comment=True,
            has_sds_type=True,
        )
        if sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        return JSONResponse(content=jsonable_encoder({"sds": sds}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put(
    "/{sds_uuid}/assistant/log/start",
    response_model=UpdateAdminSdsStartWork,
)
def update_admin_sds_assistant_log(
    *,
    db: Session = Depends(deps.get_db),
    sds_uuid: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(
            db=db, uuid=sds_uuid, has_assistant_log=True)
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        # 複数人へのアサインはできないようにする
        if len(prev_sds.assistant_logs) > 0:
            return JSONResponse(status_code=400, content="Bad Request",)

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = schemas.sds.SdsUpdateStatusId(
            status_id=StatusId.FIRST_CHECK_PROCESSING,)
        next_sds = crud.sds.update_sds_status_id(
            db=db, sds_id=prev_sds.uuid, obj_in=obj_in
        )

        obj_in_assistant_log = schemas.assistant_log.AssistantLogCreate(
            id=None,
            user_id=current_user.uuid,
            sds_id=sds_uuid,
            started_at=datetime.now(),
            ended_at=None,
            deleted_at=None,
        )
        assistant_log = crud.assistant_log.create(
            db=db, obj_in=obj_in_assistant_log)
        db.commit()

        res = jsonable_encoder(
            {"sds": next_sds, "assistant_log": assistant_log, })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put(
    "/{sds_uuid}/assistant/log/crosscheck/start",
    response_model=UpdateAdminSdsStartWork,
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
        obj_in = schemas.sds.SdsUpdateStatusId(
            status_id=StatusId.SECOND_CHECK_PROCESSING,)
        next_sds = crud.sds.update_sds_status_id(
            db=db, sds_id=prev_sds.uuid, obj_in=obj_in
        )

        obj_in_assistant_log_cross_check = schemas.assistant_log_cross_check.AssistantLogCrossCheckCreate(  # noqa E501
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

        res = jsonable_encoder({
            "sds": next_sds,
            "assistant_log_cross_check": assistant_log_cross_check,
        })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put(
    "/{sds_uuid}/assistant/log/reanalysis/start",
    response_model=schemas.base.BaseSchema,
)
def update_admin_sds_assistant_log_reanalysis_start(
    *,
    db: Session = Depends(deps.get_db),
    sds_uuid: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(db=db, uuid=sds_uuid)
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request")

        # Check if SDS status is REANALYSIS_REQUEST
        if prev_sds.status_id != StatusId.REANALYSIS_REQUEST:
            return JSONResponse(
                status_code=400,
                content={"detail": "SDSのステータスが再分析依頼ではありません"},
            )

        # Update status to REANALYSIS_PROCESSING
        obj_in = schemas.sds.SdsUpdateStatusId(
            status_id=StatusId.REANALYSIS_PROCESSING
        )
        next_sds = crud.sds.update_sds_status_id(
            db=db, sds_id=prev_sds.uuid, obj_in=obj_in
        )

        # Create assistant_log_reanalysis record
        obj_in_assistant_log_reanalysis = schemas.assistant_log_reanalysis.AssistantLogReanalysisCreate(  # noqa E501
            id=None,
            user_id=current_user.uuid,
            sds_id=sds_uuid,
            started_at=datetime.now(),
            ended_at=None,
            deleted_at=None,
        )
        assistant_log_reanalysis = crud.assistant_log_reanalysis.create(
            db=db, obj_in=obj_in_assistant_log_reanalysis
        )
        db.commit()

        res = jsonable_encoder({
            "sds": next_sds,
            "assistant_log_reanalysis": assistant_log_reanalysis,
        })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request")


@router.put("/{sds_id}", response_model=UpdateSdsResponse)
async def update_sds(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    note: str = Body(default=""),
    admin_note: str = Body(default=""),
    name: str = Body(default=""),
    status_id: int = Body(default=""),
    published_at: date = Body(default=None),
    revised_at: date = Body(default=None),
    supplier_confirmed_at: date = Body(default=None),
    sds_section14: schemas.sds_section14.SdsSection14Update = Body(default=""),
    updated_by: str = Body(default=None),
    sds_section8: schemas.sds_section8.SdsSection8Update = Body(default=""),  # noqa E501
    products: List[schemas.sds_product.SdsProductUpdate] = Body(default=[]),
    supervisor: User = Depends(deps.is_assistant_and_more),
    okta_user=Depends(deps.get_okta_user),
) -> Any:
    """
    Args: company_id(str): companyテーブルのuuid。
    Form: sds_list(list[UploadFile]): スキャンするファイルのデータ

    Returns: None

    Note:
        スキャンする前に、現在アップロードしているSDSの件数をカウントして、上限に達していたらエラーを返す。フロントでも制御する予定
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
            has_assistant_log_cannot_analysis=False,
            has_assistant_log_reanalysis=True,
            has_user_reanalysis_comment=False,
            has_sds_type=False,
        )
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # ユーザーが編集中または完了にした場合は編集できなくする
        # Allow editing for reanalysis processing status
        if prev_sds.status_id >= StatusId.ERROR and prev_sds.status_id not in [StatusId.REANALYSIS_REQUEST, StatusId.REANALYSIS_PROCESSING]:
            return JSONResponse(status_code=400, content="Bad Request",)
        is_admin = await deps.is_group_user(
            group_id_list=[*settings.OKTA_GROUP_ID_ADMIN],
            user_id=okta_user.get("uid", "")
        )
        # Admin以外はステータス変更とファイル名変更をできなくする
        if is_admin is False:
            status_id = prev_sds.status_id
            name = prev_sds.name

        crud.sds_section.update_section0(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsUpdate(
                id=prev_sds.id,
                deleted_at=None,
                name=name,
                updated_by=updated_by,
                published_at=published_at,
                revised_at=revised_at,
                supplier_confirmed_at=supplier_confirmed_at,
                status_id=status_id,
                note=note,
                admin_note=admin_note,
                sds_section8=schemas.SdsSection8Update(
                    id=prev_sds.sds_section8.id,
                    sds_id=sds_id,
                    skin_protection=sds_section8.skin_protection,
                    protective_equipment_of_skin=sds_section8.protective_equipment_of_skin,
                    deleted_at=prev_sds.sds_section8.deleted_at,
                ),
                sds_section14=schemas.SdsSection14Update(
                    id=prev_sds.sds_section14.id,
                    sds_id=sds_id,
                    # Temporary fix for un_number_list
                    # This should be updated to handle the list properly in the future
                    un_number='|'.join(sds_section14.un_number_list),
                    un_number_list=sds_section14.un_number_list,
                    deleted_at=prev_sds.sds_section14.deleted_at,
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
                    sds_id=sds_id,
                    name=product.name,
                    recommended_use=product.recommended_use,
                    restriction=product.restriction,
                    recommended_use_restriction=product.recommended_use_restriction,
                    sds_section15_list=[],
                    sds_section1_importers=[],
                    sds_section1_manufacturers=[],
                    sds_section2_list=[],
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
                        signal_word_id=product.sds_section2_label.signal_word_id,
                        deleted_at=product.sds_section2_label.deleted_at,
                    ),
                    sds_section3=schemas.SdsSection3Update(
                        id=product.sds_section3.id,
                        sds_id=sds_id,
                        sds_product_id=product.id,
                        composition_id=product.sds_section3.composition_id,
                        synonyms=product.sds_section3.synonyms,
                        aliases=product.sds_section3.aliases,
                        chemical_properties=product.sds_section3.chemical_properties,
                        material_list=[],
                        impurity_list=[],
                        deleted_at=product.sds_section3.deleted_at,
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
                    department=importer.department,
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
                    department=manufacturer.department,
                    phone=manufacturer.phone,
                    email=manufacturer.email,
                    deleted_at=manufacturer.deleted_at,
                )
                for i, product in enumerate(products)
                for manufacturer in product.sds_section1_manufacturers
            ],
        )

        crud.sds_section.update_section2(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection2Update(
                    id=section2.id,
                    sds_id=sds_id,
                    sds_product_id=orm_products[i].id,
                    item_id=section2.item_id,
                    category_id=section2.category_id,
                    sds_section2_hazard_list=[
                        schemas.SdsSection2HazardUpdate(
                            id=hazard.id,
                            sds_id=sds_id,
                            sds_section2_id=hazard.sds_section2_id,
                            hazard_id=hazard.hazard_id,
                            deleted_at=hazard.deleted_at,
                        )
                        for hazard in section2.sds_section2_hazard_list
                    ],
                    deleted_at=section2.deleted_at,
                )
                for i, product in enumerate(products)
                for j, section2 in enumerate(product.sds_section2_list)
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
                    signal_word_id=product.sds_section2_label.signal_word_id,
                    deleted_at=product.sds_section2_label.deleted_at,
                )
                for i, product in enumerate(products)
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
                    composition_id=product.sds_section3.composition_id,
                    aliases=product.sds_section3.aliases,
                    synonyms=product.sds_section3.synonyms,
                    chemical_properties=product.sds_section3.chemical_properties,
                    deleted_at=product.sds_section3.deleted_at,
                    material_list=[
                        schemas.SdsSection3MaterialUpdate(
                            id=material.id,
                            sds_id=sds_id,
                            sds_section3_id=material.sds_section3_id,
                            parent_material_id=getattr(material, 'parent_material_id', None),
                            temp_material_id=getattr(material, 'temp_material_id', None),
                            temp_parent_material_id=getattr(material, 'temp_parent_material_id', None),
                            material_name=material.material_name,
                            concentration=material.concentration,
                            encs_number=material.encs_number,
                            ishl_number=material.ishl_number,
                            is_stated=material.is_stated,
                            concentration_inequality_sign=material.concentration_inequality_sign,  # noqa E501
                            concentration_unit=material.concentration_unit,
                            concentration_min=material.concentration_min,
                            concentration_max=material.concentration_max,
                            deleted_at=material.deleted_at,
                            cas_list=[
                                schemas.SdsSection3CasUpdate(
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section3_material_id=cas.sds_section3_material_id,  # noqa E501
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in product.sds_section3.material_list
                    ],
                    impurity_list=[
                        schemas.SdsSection3ImpurityMaterialUpdate(
                            id=impurity.id,
                            sds_id=sds_id,
                            sds_section3_id=impurity.sds_section3_id,
                            parent_impurity_material_id=getattr(impurity, 'parent_impurity_material_id', None),
                            temp_impurity_material_id=getattr(impurity, 'temp_impurity_material_id', None),
                            temp_parent_impurity_material_id=getattr(impurity, 'temp_parent_impurity_material_id', None),
                            material_name=impurity.material_name,
                            concentration=impurity.concentration,
                            concentration_inequality_sign=impurity.concentration_inequality_sign,  # noqa E501
                            concentration_unit=impurity.concentration_unit,
                            concentration_min=impurity.concentration_min,
                            concentration_max=impurity.concentration_max,
                            deleted_at=impurity.deleted_at,
                            encs_number=impurity.encs_number,
                            ishl_number=impurity.ishl_number,
                            is_stated=impurity.is_stated,
                            cas_list=[
                                schemas.SdsSection3ImpurityCasUpdate(
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section3_impurity_material_id=cas.sds_section3_impurity_material_id,  # noqa E501
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
                                )
                                for cas in getattr(impurity, 'cas_list', []) or []
                            ],
                        )
                        for impurity in getattr(product.sds_section3, 'impurity_list', []) or []
                    ],
                )
                for i, product in enumerate(products)
            ],
        )

        crud.sds_section.update_section8(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSection8Update(
                id=sds_section8.id,
                sds_id=sds_id,
                skin_protection=sds_section8.skin_protection,
                protective_equipment_of_skin=sds_section8.protective_equipment_of_skin,
                deleted_at=sds_section8.deleted_at,
            ),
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
                            sds_section8_acgih_id=material.sds_section8_acgih_id,  # noqa E501
                            deleted_at=material.deleted_at,
                            cas_list=[
                                schemas.SdsSection8ACGIHCasUpdate(
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section8_acgih_material_id=cas.sds_section8_acgih_material_id,  # noqa E501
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
                    category_concentration_id=section8.category_concentration_id,  # noqa E501
                    category_dust_id=section8.category_dust_id,
                    category_dust_respirable_id=section8.category_dust_respirable_id,  # noqa E501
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
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section8_jsoh_material_id=cas.sds_section8_jsoh_material_id,  # noqa E501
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
                            sds_section8_dnel_dmel_id=material.sds_section8_dnel_dmel_id,  # noqa E501
                            material_name=material.material_name,
                            deleted_at=material.deleted_at,
                            cas_list=[
                                schemas.SdsSection8DNELDMELCasUpdate(
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section8_dnel_dmel_material_id=cas.sds_section8_dnel_dmel_material_id,  # noqa E501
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
                    physical_condition=section9.physical_condition,
                    form=section9.form,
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
                    unit_id=flash_point.unit_id,
                    flash_point_min=flash_point.flash_point_min,
                    flash_point_max=flash_point.flash_point_max,
                    flash_point_inequality_sign=flash_point.flash_point_inequality_sign,  # noqa E501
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
                    unit_id=boiling_point.unit_id,
                    boiling_point_min=boiling_point.boiling_point_min,
                    boiling_point_max=boiling_point.boiling_point_max,
                    boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,  # noqa E501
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
                # Temporary fix for un_number_list
                # This should be updated to handle the list properly in the future
                un_number='|'.join(sds_section14.un_number_list),
                un_number_list=sds_section14.un_number_list,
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
                    applicable_id=section15.applicable_id,
                    applicable=True if section15.applicable_id == 1 else False,
                    text=section15.text,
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
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section15_material_id=cas.sds_section15_material_id,  # noqa E501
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

        next_sds = crud.sds.get_sds(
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
            has_assistant_log_cannot_analysis=False,
            has_user_reanalysis_comment=False,
            has_sds_type=False,
            is_order_by_desc=True,
        )
        return JSONResponse(content=jsonable_encoder({"sds": next_sds}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put("/{sds_id}/status_id", response_model=UpdateSdsStatusIdResponse)
async def update_sds_status_id(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    obj_in: schemas.sds.SdsUpdateStatusId = Body(None),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    """
    SDSのステータスを更新する
    """
    try:
        prev_sds = crud.sds.get_sds(db=db, uuid=sds_id, has_section14=True)

        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        # DBに保存
        crud.sds.update_sds_status_id(
            db=db, sds_id=prev_sds.uuid, obj_in=obj_in)

        db.commit()
        db.refresh(prev_sds)

        return JSONResponse(content=jsonable_encoder({"sds": prev_sds}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/delete", response_model=DeleteSdsesResponse)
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
        denied_sds_list = []
        for sds in sdses:
            if sds.status_id in [
                StatusId.FIRST_CHECK_PROCESSING,
                StatusId.FIRST_CHECK_DONE,
                StatusId.SECOND_CHECK_PROCESSING,
            ]:
                denied_sds_list.append({"uuid": sds.uuid, "name": sds.name})

        if denied_sds_list:
            return JSONResponse(content={
                "detail": "分析中のデータは削除できません",
                "denied_sds_list": denied_sds_list
            }, status_code=400)

        sdses = crud.sds.updateDeletedAtBulk(
            db=db, uuid_list=sds_uuid_list, deleted_at=datetime.now(),
        )
        db.commit()
        return JSONResponse(content=jsonable_encoder({"sdses": sdses}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            content="処理中にエラーが発生しました。時間を置いて再度実行してください。",
            status_code=400,
        )


@router.post("/{sds_id}/analysis")
def update_sds_by_ai(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    is_admin: User = Depends(deps.is_admin),
) -> Any:
    try:
        sds = crud.sds.get_sds(
            db=db,
            uuid=sds_id,
            has_product=False,
            has_section1=False,
            has_section2=False,
            has_section3=False,
            has_section8=False,
            has_section8_acgih=False,
            has_section8_jsoh=False,
            has_section8_dnel_dmel=False,
            has_section9=False,
            has_section14=False,
            has_section15=False,
            has_assistant_log=False,
            has_assistant_log_cross_check=False,
            has_assistant_log_cannot_analysis=False,
            has_user_reanalysis_comment=False,
            has_sds_type=False,
        )
        if sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if sds.status_id >= StatusId.FIRST_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)

        client = tasks_v2.CloudTasksClient()

        project = settings.PDF_ANALYSIS_CLOUD_TASKS_PROJECT_ID
        location = settings.PDF_ANALYSIS_CLOUD_TASKS_LOCATION
        queue = settings.PENDING_PDFANALYSIS_QUEUE_NAME
        parent = client.queue_path(project, location, queue)

        access_token = generate_jwt_token(
            db=db,
            user_uuid=settings.BOT_USER_UUID,
            company_id="",
            used_token_type=UsedTokenType.ACCESS_TOKEN.value,
            delta=timedelta(minutes=60 * 24 * 3),
        )

        payload = json.dumps({
            "sds_id": sds.uuid,
            "replaced_name": sds.replaced_name,
            "resource_name": f"sds/{sds.company_id}/{sds.timestamp}.{sds.replaced_name}",
        }).encode("utf-8")

        task = tasks_v2.Task(
            http_request=tasks_v2.HttpRequest(
                http_method=tasks_v2.HttpMethod.POST,
                url=settings.PDF_ANALYSIS_EXECUTION_URL,
                headers={
                    "Authorization": f"Bearer {access_token}",
                    "Content-Type": "application/json"
                },
                body=payload,
            ),
        )

        response = client.create_task(
            tasks_v2.CreateTaskRequest(
                parent=parent,
                task=task,
            )
        )

        cloud_logger.log("info", f"Created Cloud Task: {response.name}")

        return JSONResponse(content={})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
