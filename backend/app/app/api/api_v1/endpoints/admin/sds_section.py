from datetime import datetime, date
import traceback
from typing import Any, List, Optional

from app import crud, schemas
from app.api import deps
from app.models.user import User
from app.constant.enum import (
    Section2GHSItemId,
    Section2GHSCategoryId,
    StatusId,
)
from app.plugin.cloud_logger import CloudLogger

from fastapi import APIRouter, Depends, Body
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


class CreateSdsProductRequestBody(schemas.base.BaseSchema):
    sds_products: List[schemas.sds_product.SdsProductCreate]  # noqa E501


class CreateSection1RequestBody(schemas.base.BaseSchema):
    sds_section1_importers: List[schemas.sds_section1.SdsSection1ImporterCreate]  # noqa E501
    sds_section1_manufacturers: List[schemas.sds_section1.SdsSection1ManufacturerCreate]  # noqa E501


class CreateSection3RequestBody(schemas.base.BaseSchema):
    sds_id: str
    composition_id: int
    deleted_at: Optional[datetime]
    material_list: List[schemas.SdsSection3MaterialCreate]  # noqa E501


class CreateSection8ExposureRequestBody(schemas.base.BaseSchema):
    sds_section8_acgih_list: List[schemas.SdsSection8ACGIHCreate]  # noqa E501
    sds_section8_jsoh_list: List[schemas.SdsSection8JSOHCreate]  # noqa E501
    sds_section8_dnel_dmel_list: List[schemas.SdsSection8DNELDMELCreate]  # noqa E501


class CreateSection9RequestBody(schemas.base.BaseSchema):
    sds_section9_list: List[schemas.SdsSection9Create]  # noqa E501
    sds_section9_flash_point_list: List[schemas.SdsSection9FlashPointCreate]  # noqa E501
    sds_section9_boiling_point_list: List[schemas.SdsSection9BoilingPointCreate]  # noqa E501


@router.post(
    "/{sds_id}/section0",
    response_model=schemas.sds.SdsResponse,
)
def create_sds_section0(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds: schemas.sds.SdsCreateFromAI,
    current_user: User = Depends(deps.is_admin),
) -> Any:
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
            has_user_reanalysis_comment=False,
            has_sds_type=False,
        )
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 一次チェックが開始したら、それ以降は変更できない
        if prev_sds.status_id >= StatusId.FIRST_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)

        prev_section_update = crud.sds_section_update_by_ai.get(
            db=db,
            sds_id=sds_id,
        )
        if prev_section_update is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if prev_section_update.is_updated_section0 is True:
            return JSONResponse(status_code=400, content="Bad Request",)

        admin_note = ""
        if sds.revised_at is not None and (date.today() - sds.revised_at).days >= 1825:
            admin_note = "改訂日から既に5年が経過しています。サプライヤーに最新状況を確認しましょう。（SDSをケミカンにアップロードした日と最新改訂日との差が5年以上経過しているSDSは1-3章までしかデータ化されません）\nサプライヤーからこのままお使いくださいとの連絡をもらった場合は、改訂日を編集の上、再データ化依頼を行なってください。（その場合は15章までデータ化されます）"

        crud.sds_section.update_section0(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsUpdate(
                id=prev_sds.id,
                deleted_at=None,
                name=prev_sds.name,
                updated_by=prev_sds.updated_by,
                published_at=sds.published_at,
                revised_at=sds.revised_at,
                status_id=prev_sds.status_id,
                note=prev_sds.note,
                admin_note=prev_sds.admin_note + admin_note,
                sds_section8_list=prev_sds.sds_section8_list,
                sds_section14=schemas.SdsSection14Update(
                    id=prev_sds.sds_section14.id,
                    sds_id=sds_id,
                    un_number=prev_sds.sds_section14.un_number,
                    deleted_at=None,
                ),
                sds_products=[],
            ),
        )

        crud.sds_section_update_by_ai.update(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSectionUpdatedByAiUpdate(
                sds_id=sds_id,
                is_updated_section0=True,  # noqa E501
                is_updated_product=prev_section_update.is_updated_product,  # noqa E501
                is_updated_section1=prev_section_update.is_updated_section1,  # noqa E501
                is_updated_section2_ghs=prev_section_update.is_updated_section2_ghs,  # noqa E501
                is_updated_section2_label=prev_section_update.is_updated_section2_label,  # noqa E501
                is_updated_section3=prev_section_update.is_updated_section3,  # noqa E501
                is_updated_section8=prev_section_update.is_updated_section8,  # noqa E501
                is_updated_section8_acgih=prev_section_update.is_updated_section8_acgih,  # noqa E501
                is_updated_section8_jsoh=prev_section_update.is_updated_section8_jsoh,  # noqa E501
                is_updated_section8_dnel_dmel=prev_section_update.is_updated_section8_dnel_dmel,  # noqa E501
                is_updated_section9=prev_section_update.is_updated_section9,  # noqa E501
                is_updated_section14=prev_section_update.is_updated_section14,  # noqa E501
                is_updated_section15=prev_section_update.is_updated_section15,  # noqa E501
            ),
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
        )
        return JSONResponse(content=jsonable_encoder(next_sds))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product",
    response_model=List[schemas.SdsProductResponse]
)
def create_sds_products(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_products: List[schemas.sds_product.SdsProductCreate],
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(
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
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 一次チェックが開始したら、それ以降は変更できない
        if prev_sds.status_id >= StatusId.FIRST_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)

        prev_updated_by_ai = crud.sds_section_update_by_ai.get(
            db=db,
            sds_id=sds_id,
        )
        if prev_updated_by_ai is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if prev_updated_by_ai.is_updated_product is True:
            return JSONResponse(status_code=400, content="Bad Request",)

        list_obj_in = [schemas.sds_product.SdsProductCreate(
            name=sds_product.name,
            sds_id=sds_id,
            deleted_at=None,
            sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                id=0,
                sds_id=sds_id,
                sds_product_id=0,
                bomb=False,
                fire=False,
                fire_circle=False,
                gas=False,
                toxic=False,
                corrosion=False,
                exclamation=False,
                health=False,
                environment=False,
                signal_words='なし',
                deleted_at=None,
            ),
            sds_section2_list=[
                schemas.SdsSection2Create(
                    id=0,
                    sds_id=sds_id,
                    sds_product_id=0,
                    item_id=item_id,
                    category_id=Section2GHSCategoryId.DEFAULT,
                    sds_section2_hazard_list=[],
                    deleted_at=None,
                )
                for item_id in Section2GHSItemId
            ],
            sds_section3=schemas.sds_section3.SdsSection3Create(
                sds_id=sds_id,
                sds_product_id=0,
                composition_id=0,
                deleted_at=None,
                material_list=[]
            ),
            sds_section1_importers=[],
            sds_section1_manufacturers=[],
            sds_section8_jsoh_list=[],
            sds_section8_dnel_dmel_list=[],
            sds_section8_acgih_list=[],
            sds_section9_list=[],
            sds_section9_flash_point_list=[],
            sds_section9_boiling_point_list=[],
            sds_section15_list=[],
        ) for sds_product in sds_products]

        product = crud.sds_section.create_sds_products(
            db=db, list_obj_in=list_obj_in)

        prev_section_update = crud.sds_section_update_by_ai.get(
            db=db,
            sds_id=sds_id,
        )
        if prev_section_update is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        crud.sds_section_update_by_ai.update(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSectionUpdatedByAiUpdate(
                sds_id=sds_id,
                is_updated_section0=prev_section_update.is_updated_section0,  # noqa E501
                is_updated_product=True,  # noqa E501
                is_updated_section1=prev_section_update.is_updated_section1,  # noqa E501
                is_updated_section2_ghs=prev_section_update.is_updated_section2_ghs,  # noqa E501
                is_updated_section2_label=prev_section_update.is_updated_section2_label,  # noqa E501
                is_updated_section3=prev_section_update.is_updated_section3,  # noqa E501
                is_updated_section8=prev_section_update.is_updated_section8,  # noqa E501
                is_updated_section8_acgih=prev_section_update.is_updated_section8_acgih,  # noqa E501
                is_updated_section8_jsoh=prev_section_update.is_updated_section8_jsoh,  # noqa E501
                is_updated_section8_dnel_dmel=prev_section_update.is_updated_section8_dnel_dmel,  # noqa E501
                is_updated_section9=prev_section_update.is_updated_section9,  # noqa E501
                is_updated_section14=prev_section_update.is_updated_section14,  # noqa E501
                is_updated_section15=prev_section_update.is_updated_section15,  # noqa E501
            ),
        )

        db.commit()

        return JSONResponse(content=jsonable_encoder(product), status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/section1",
)
def create_sdses_section1(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    body: CreateSection1RequestBody,
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(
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
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 一次チェックが開始したら、それ以降は変更できない
        if prev_sds.status_id >= StatusId.FIRST_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)

        prev_section_update = crud.sds_section_update_by_ai.get(
            db=db,
            sds_id=sds_id,
        )
        if prev_section_update is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if prev_section_update.is_updated_section1 is True:
            return JSONResponse(status_code=400, content="Bad Request",)

        sds_products = crud.sds_section.get_sds_products(
            db=db,
            uuid=sds_id,
        )

        obj_in_importers: List[schemas.SdsSection1ImporterCreate] = []
        obj_in_manufacturers: List[schemas.SdsSection1ManufacturerCreate] = []
        for sds_product in sds_products:
            for importer in body.sds_section1_importers:
                obj_in_importers.append(schemas.SdsSection1ImporterCreate(
                    id=0,
                    sds_id=sds_id,
                    sds_product_id=sds_product.id,
                    name=importer.name,
                    address=importer.address,
                    phone=importer.phone,
                    email=importer.email,
                    deleted_at=None,
                ))

            for manufacturer in body.sds_section1_manufacturers:
                obj_in_manufacturers.append(schemas.SdsSection1ManufacturerCreate(  # noqa E501
                    id=0,
                    sds_id=sds_id,
                    sds_product_id=sds_product.id,
                    name=manufacturer.name,
                    address=manufacturer.address,
                    phone=manufacturer.phone,
                    email=manufacturer.email,
                    deleted_at=None,
                ))
        crud.sds_section.create_section1_importers(
            db=db,
            list_obj_in=obj_in_importers,
        )

        crud.sds_section.create_section1_manufacturers(
            db=db,
            list_obj_in=obj_in_manufacturers,
        )

        crud.sds_section_update_by_ai.update(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSectionUpdatedByAiUpdate(
                sds_id=sds_id,
                is_updated_section0=prev_section_update.is_updated_section0,  # noqa E501
                is_updated_product=prev_section_update.is_updated_product,  # noqa E501
                is_updated_section1=True,  # noqa E501
                is_updated_section2_ghs=prev_section_update.is_updated_section2_ghs,  # noqa E501
                is_updated_section2_label=prev_section_update.is_updated_section2_label,  # noqa E501
                is_updated_section3=prev_section_update.is_updated_section3,  # noqa E501
                is_updated_section8=prev_section_update.is_updated_section8,  # noqa E501
                is_updated_section8_acgih=prev_section_update.is_updated_section8_acgih,  # noqa E501
                is_updated_section8_jsoh=prev_section_update.is_updated_section8_jsoh,  # noqa E501
                is_updated_section8_dnel_dmel=prev_section_update.is_updated_section8_dnel_dmel,  # noqa E501
                is_updated_section9=prev_section_update.is_updated_section9,  # noqa E501
                is_updated_section14=prev_section_update.is_updated_section14,  # noqa E501
                is_updated_section15=prev_section_update.is_updated_section15,  # noqa E501
            ),
        )

        db.commit()

        return JSONResponse(
            content={},
            status_code=200,
        )

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/section2/label",  # noqa E501
    response_model=schemas.SdsSection2Update,
)
def create_sdses_section2_label(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    body: schemas.SdsSection2LabelUpdate,
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(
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
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 一次チェックが開始したら、それ以降は変更できない
        if prev_sds.status_id >= StatusId.FIRST_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)

        prev_section_update = crud.sds_section_update_by_ai.get(
            db=db,
            sds_id=sds_id,
        )
        if prev_section_update is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if prev_section_update.is_updated_section2_label is True:
            return JSONResponse(status_code=400, content="Bad Request",)

        section2_label_list = crud.sds_section.get_sds_section2_label(
            db=db,
            uuid=sds_id,
        )

        crud.sds_section.update_section2_label(
            db=db,
            sds_id=sds_id,
            obj_in=[
                schemas.SdsSection2LabelUpdate(
                    id=label.id,
                    sds_id=label.sds_id,
                    sds_product_id=label.sds_product_id,
                    bomb=body.bomb,
                    fire=body.fire,
                    fire_circle=body.fire_circle,
                    gas=body.gas,
                    toxic=body.toxic,
                    corrosion=body.corrosion,
                    exclamation=body.exclamation,
                    health=body.health,
                    environment=body.environment,
                    signal_words=body.signal_words,
                    deleted_at=None,
                )
                for label in section2_label_list
            ],
        )

        crud.sds_section_update_by_ai.update(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSectionUpdatedByAiUpdate(
                sds_id=sds_id,
                is_updated_section0=prev_section_update.is_updated_section0,  # noqa E501
                is_updated_product=prev_section_update.is_updated_product,  # noqa E501
                is_updated_section1=prev_section_update.is_updated_section1,  # noqa E501
                is_updated_section2_ghs=prev_section_update.is_updated_section2_ghs,  # noqa E501
                is_updated_section2_label=True,  # noqa E501
                is_updated_section3=prev_section_update.is_updated_section3,
                is_updated_section8=prev_section_update.is_updated_section8,  # noqa E501
                is_updated_section8_acgih=prev_section_update.is_updated_section8_acgih,  # noqa E501
                is_updated_section8_jsoh=prev_section_update.is_updated_section8_jsoh,  # noqa E501
                is_updated_section8_dnel_dmel=prev_section_update.is_updated_section8_dnel_dmel,  # noqa E501
                is_updated_section9=prev_section_update.is_updated_section9,  # noqa E501
                is_updated_section14=prev_section_update.is_updated_section14,  # noqa E501
                is_updated_section15=prev_section_update.is_updated_section15,  # noqa E501
            ),
        )

        db.commit()

        return JSONResponse(
            content={},
            status_code=200,
        )

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/section2/ghs",  # noqa E501
    response_model=schemas.SdsSection2Update,
)
def create_sdses_section2_ghs(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    body: List[schemas.SdsSection2Update] = Body(default=[]),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(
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
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 一次チェックが開始したら、それ以降は変更できない
        if prev_sds.status_id >= StatusId.FIRST_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)

        prev_section_update = crud.sds_section_update_by_ai.get(
            db=db,
            sds_id=sds_id,
        )
        if prev_section_update is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if prev_section_update.is_updated_section2_ghs is True:
            return JSONResponse(status_code=400, content="Bad Request",)

        section2_ghs_list = crud.sds_section.get_sds_section2_ghs(
            db=db,
            uuid=sds_id,
        )
        obj_in_list = [
            schemas.SdsSection2Update(
                id=ghs.id,
                sds_id=ghs.sds_id,
                sds_product_id=ghs.sds_product_id,
                item_id=ghs.item_id,
                category_id=ghs.category_id,
                sds_section2_hazard_list=ghs.sds_section2_hazard_list,
                deleted_at=None,
            )
            for ghs in section2_ghs_list
        ]
        obj_in_add_list = []
        for i, b in enumerate(body):
            item_index = [_i for _i, _b in enumerate(body) if _b.item_id == b.item_id]  # noqa E501
            for j, obj_in in enumerate(obj_in_list):
                if b.item_id == obj_in.item_id:
                    if len(item_index) == 0:
                        pass
                    else:
                        if i == item_index[0]:
                            obj_in_list[j].category_id = b.category_id
                            obj_in_list[j].sds_section2_hazard_list = b.sds_section2_hazard_list
                        else:
                            obj_in_add_list.append(schemas.SdsSection2Update(
                                id=b.id,
                                sds_id=sds_id,
                                sds_product_id=obj_in.sds_product_id,
                                item_id=b.item_id,
                                category_id=b.category_id,
                                sds_section2_hazard_list=b.sds_section2_hazard_list,
                                deleted_at=None,
                            ))
        obj_in_list.extend(obj_in_add_list)

        crud.sds_section.update_section2(
            db=db,
            sds_id=sds_id,
            obj_in=obj_in_list,
        )

        crud.sds_section_update_by_ai.update(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSectionUpdatedByAiUpdate(
                sds_id=sds_id,
                is_updated_section0=prev_section_update.is_updated_section0,  # noqa E501
                is_updated_product=prev_section_update.is_updated_product,  # noqa E501
                is_updated_section1=prev_section_update.is_updated_section1,  # noqa E501
                is_updated_section2_ghs=True,  # noqa E501
                is_updated_section2_label=prev_section_update.is_updated_section2_label,  # noqa E501
                is_updated_section3=prev_section_update.is_updated_section3,
                is_updated_section8=prev_section_update.is_updated_section8,  # noqa E501
                is_updated_section8_acgih=prev_section_update.is_updated_section8_acgih,  # noqa E501
                is_updated_section8_jsoh=prev_section_update.is_updated_section8_jsoh,  # noqa E501
                is_updated_section8_dnel_dmel=prev_section_update.is_updated_section8_dnel_dmel,  # noqa E501
                is_updated_section9=prev_section_update.is_updated_section9,  # noqa E501
                is_updated_section14=prev_section_update.is_updated_section14,  # noqa E501
                is_updated_section15=prev_section_update.is_updated_section15,  # noqa E501
            ),
        )

        db.commit()

        return JSONResponse(
            content={},
            status_code=200,
        )

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)



@router.post(
    "/{sds_id}/product/section3",  # noqa E501
    response_model=schemas.SdsSection3Create,
)
def create_sdses_section3(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    body: CreateSection3RequestBody,
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(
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
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 一次チェックが開始したら、それ以降は変更できない
        if prev_sds.status_id >= StatusId.FIRST_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)

        prev_section_update = crud.sds_section_update_by_ai.get(
            db=db,
            sds_id=sds_id,
        )
        if prev_section_update is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if prev_section_update.is_updated_section3 is True:
            return JSONResponse(status_code=400, content="Bad Request",)

        section3_list = crud.sds_section.get_sds_section3(
            db=db,
            uuid=sds_id,
        )

        obj_in: List[schemas.SdsSection3Update] = []
        for section3 in section3_list:
            obj_in.append(schemas.SdsSection3Update(
                id=section3.id,
                sds_id=sds_id,
                sds_product_id=section3.sds_product_id,
                composition_id=body.composition_id,
                deleted_at=None,
                material_list=[
                    schemas.SdsSection3MaterialUpdate(
                        id=0,
                        sds_id=sds_id,
                        sds_section3_id=section3.id,
                        material_name=material.material_name,
                        concentration=material.concentration,
                        encs_number=material.encs_number,
                        ishl_number=material.ishl_number,
                        is_stated=material.is_stated,
                        concentration_inequality_sign=material.concentration_inequality_sign,  # noqa E501
                        concentration_unit=material.concentration_unit,
                        concentration_min=material.concentration_min,
                        concentration_max=material.concentration_max,
                        cas_list=[
                            schemas.SdsSection3CasUpdate(
                                id=0,
                                sds_id=sds_id,
                                sds_section3_material_id=0,
                                cas_number=cas.cas_number,
                                deleted_at=None,
                            )
                            for cas in material.cas_list
                        ],
                        deleted_at=None,
                    )
                    for material in body.material_list
                ],
            ))

        crud.sds_section.update_section3(
            db=db,
            sds_id=sds_id,
            obj_in=obj_in,
        )

        crud.sds_section_update_by_ai.update(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSectionUpdatedByAiUpdate(
                sds_id=sds_id,
                is_updated_section0=prev_section_update.is_updated_section0,  # noqa E501
                is_updated_product=prev_section_update.is_updated_product,  # noqa E501
                is_updated_section1=prev_section_update.is_updated_section1,  # noqa E501
                is_updated_section2_ghs=prev_section_update.is_updated_section2_ghs,  # noqa E501
                is_updated_section2_label=prev_section_update.is_updated_section2_label,  # noqa E501
                is_updated_section3=True,
                is_updated_section8=prev_section_update.is_updated_section8,  # noqa E501
                is_updated_section8_acgih=prev_section_update.is_updated_section8_acgih,  # noqa E501
                is_updated_section8_jsoh=prev_section_update.is_updated_section8_jsoh,  # noqa E501
                is_updated_section8_dnel_dmel=prev_section_update.is_updated_section8_dnel_dmel,  # noqa E501
                is_updated_section9=prev_section_update.is_updated_section9,  # noqa E501
                is_updated_section14=prev_section_update.is_updated_section14,  # noqa E501
                is_updated_section15=prev_section_update.is_updated_section15,  # noqa E501
            ),
        )

        db.commit()

        return JSONResponse(
            content={},
            status_code=200,
        )

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/{sds_id}/product/section8/skin_protection")
def create_sdses_section8_skin_protection(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    body: List[schemas.SdsSection8Update] = Body(default=[]),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(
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
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 一次チェックが開始したら、それ以降は変更できない
        if prev_sds.status_id >= StatusId.FIRST_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)

        prev_section_update = crud.sds_section_update_by_ai.get(
            db=db,
            sds_id=sds_id,
        )
        if prev_section_update is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if prev_section_update.is_updated_section8 is True:
            return JSONResponse(status_code=400, content="Bad Request",)

        section8_list = crud.sds_section.get_sds_section8(
            db=db,
            uuid=sds_id,
        )

        if len(section8_list) == 0:
            crud.sds_section.create_section8(
                db=db,
                sds_id=sds_id,
                obj_in=body,
            )
        else:
            crud.sds_section.update_section8(
                db=db,
                sds_id=sds_id,
                obj_in=[
                    schemas.SdsSection8Update(
                        skin_protection=body[0].skin_protection,
                        id=section8.id,
                        sds_id=section8.sds_id,
                    )
                    for section8 in section8_list
                ],
            )

        crud.sds_section_update_by_ai.update(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSectionUpdatedByAiUpdate(
                sds_id=sds_id,
                is_updated_section0=prev_section_update.is_updated_section0,  # noqa E501
                is_updated_product=prev_section_update.is_updated_product,  # noqa E501
                is_updated_section1=prev_section_update.is_updated_section1,  # noqa E501
                is_updated_section2_ghs=prev_section_update.is_updated_section2_ghs,  # noqa E501
                is_updated_section2_label=prev_section_update.is_updated_section2_label,  # noqa E501
                is_updated_section3=prev_section_update.is_updated_section3,  # noqa E501
                is_updated_section8=True,  # noqa E501
                is_updated_section8_acgih=prev_section_update.is_updated_section8_acgih,  # noqa E501
                is_updated_section8_jsoh=prev_section_update.is_updated_section8_jsoh,  # noqa E501
                is_updated_section8_dnel_dmel=prev_section_update.is_updated_section8_dnel_dmel,  # noqa E501
                is_updated_section9=prev_section_update.is_updated_section9,  # noqa E501
                is_updated_section14=prev_section_update.is_updated_section14,  # noqa E501
                is_updated_section15=prev_section_update.is_updated_section15,  # noqa E501
            ),
        )

        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/{sds_id}/product/section8/exposure")
def create_sdses_section8_exposure(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    body: CreateSection8ExposureRequestBody,
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(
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
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 一次チェックが開始したら、それ以降は変更できない
        if prev_sds.status_id >= StatusId.FIRST_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)

        prev_section_update = crud.sds_section_update_by_ai.get(
            db=db,
            sds_id=sds_id,
        )
        if prev_section_update is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if (
            prev_section_update.is_updated_section8_acgih is True or
            prev_section_update.is_updated_section8_jsoh is True or
            prev_section_update.is_updated_section8_dnel_dmel is True
        ):
            return JSONResponse(status_code=400, content="Bad Request",)

        sds_products = crud.sds_section.get_sds_products(
            db=db,
            uuid=sds_id,
        )

        crud.sds_section.create_section8_acgih(
            db=db,
            obj_in_list=[
                section8.copy(update={"sds_product_id": sds_product.id})
                for sds_product in sds_products
                for section8 in body.sds_section8_acgih_list
            ],
        )

        crud.sds_section.create_section8_jsoh(
            db=db,
            obj_in_list=[
                section8.copy(update={"sds_product_id": sds_product.id})
                for sds_product in sds_products
                for section8 in body.sds_section8_jsoh_list
            ],
        )

        crud.sds_section.create_section8_dnel_dmel(
            db=db,
            obj_in_list=[
                section8.copy(update={"sds_product_id": sds_product.id})
                for sds_product in sds_products
                for section8 in body.sds_section8_dnel_dmel_list
            ],
        )

        crud.sds_section_update_by_ai.update(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSectionUpdatedByAiUpdate(
                sds_id=sds_id,
                is_updated_section0=prev_section_update.is_updated_section0,  # noqa E501
                is_updated_product=prev_section_update.is_updated_product,  # noqa E501
                is_updated_section1=prev_section_update.is_updated_section1,  # noqa E501
                is_updated_section2_ghs=prev_section_update.is_updated_section2_ghs,  # noqa E501
                is_updated_section2_label=prev_section_update.is_updated_section2_label,  # noqa E501
                is_updated_section3=prev_section_update.is_updated_section3,  # noqa E501
                is_updated_section8=prev_section_update.is_updated_section8,  # noqa E501
                is_updated_section8_acgih=True,  # noqa E501
                is_updated_section8_jsoh=True,  # noqa E501
                is_updated_section8_dnel_dmel=True,  # noqa E501
                is_updated_section9=prev_section_update.is_updated_section9,  # noqa E501
                is_updated_section14=prev_section_update.is_updated_section14,  # noqa E501
                is_updated_section15=prev_section_update.is_updated_section15,  # noqa E501
            ),
        )

        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/{sds_id}/product/section9")
def create_sdses_section9(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    body: CreateSection9RequestBody,
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(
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
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 一次チェックが開始したら、それ以降は変更できない
        if prev_sds.status_id >= StatusId.FIRST_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)

        prev_section_update = crud.sds_section_update_by_ai.get(
            db=db,
            sds_id=sds_id,
        )
        if prev_section_update is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if prev_section_update.is_updated_section9 is True:
            return JSONResponse(status_code=400, content="Bad Request",)

        sds_products = crud.sds_section.get_sds_products(
            db=db,
            uuid=sds_id,
        )

        crud.sds_section.create_section9(
            db=db,
            obj_in_list=[
                schemas.SdsSection9Create(
                    id=None,
                    sds_id=sds_id,
                    sds_product_id=sds_product.id,
                    condition=section9.condition,
                    physical_condition=section9.physical_condition,
                    form=section9.form,
                    flash_point="",
                    measurement_method="",
                    deleted_at=None,
                )
                for sds_product in sds_products
                for section9 in body.sds_section9_list
            ],
        )

        crud.sds_section.create_section9_flash_point(
            db=db,
            obj_in_list=[
                schemas.SdsSection9FlashPointCreate(
                    id=None,
                    sds_id=sds_id,
                    sds_product_id=sds_product.id,
                    flash_point=flash_point.flash_point,
                    unit_id=flash_point.unit_id,
                    flash_point_min=flash_point.flash_point_min,
                    flash_point_max=flash_point.flash_point_max,
                    flash_point_inequality_sign=flash_point.flash_point_inequality_sign,  # noqa E501
                    measurement_method=flash_point.measurement_method,
                    deleted_at=None,
                )
                for sds_product in sds_products
                for flash_point in body.sds_section9_flash_point_list
            ],
        )

        crud.sds_section.create_section9_boiling_point(
            db=db,
            obj_in_list=[
                schemas.SdsSection9BoilingPointCreate(
                    id=None,
                    sds_id=sds_id,
                    sds_product_id=sds_product.id,
                    boiling_point=boiling_point.boiling_point,
                    unit_id=boiling_point.unit_id,
                    boiling_point_min=boiling_point.boiling_point_min,
                    boiling_point_max=boiling_point.boiling_point_max,
                    boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,  # noqa E501
                    measurement_method=boiling_point.measurement_method,
                    deleted_at=None,
                )
                for sds_product in sds_products
                for boiling_point in body.sds_section9_boiling_point_list
            ],
        )

        crud.sds_section_update_by_ai.update(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSectionUpdatedByAiUpdate(
                sds_id=sds_id,
                is_updated_section0=prev_section_update.is_updated_section0,  # noqa E501
                is_updated_product=prev_section_update.is_updated_product,  # noqa E501
                is_updated_section1=prev_section_update.is_updated_section1,  # noqa E501
                is_updated_section2_ghs=prev_section_update.is_updated_section2_ghs,  # noqa E501
                is_updated_section2_label=prev_section_update.is_updated_section2_label,  # noqa E501
                is_updated_section3=prev_section_update.is_updated_section3,  # noqa E501
                is_updated_section8=prev_section_update.is_updated_section8,  # noqa E501
                is_updated_section8_acgih=prev_section_update.is_updated_section8_acgih,  # noqa E501
                is_updated_section8_jsoh=prev_section_update.is_updated_section8_jsoh,  # noqa E501
                is_updated_section8_dnel_dmel=prev_section_update.is_updated_section8_dnel_dmel,  # noqa E501
                is_updated_section9=True,  # noqa E501
                is_updated_section14=prev_section_update.is_updated_section14,  # noqa E501
                is_updated_section15=prev_section_update.is_updated_section15,  # noqa E501
            ),
        )

        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/{sds_id}/product/section14")
def create_sdses_section14(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    body: schemas.SdsSection14Update,
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(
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
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 一次チェックが開始したら、それ以降は変更できない
        if prev_sds.status_id >= StatusId.FIRST_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)

        prev_section_update = crud.sds_section_update_by_ai.get(
            db=db,
            sds_id=sds_id,
        )
        if prev_section_update is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if prev_section_update.is_updated_section14 is True:
            return JSONResponse(status_code=400, content="Bad Request",)

        crud.sds_section.update_section14(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSection14Update(
                sds_id=sds_id,
                un_number=body.un_number,
                deleted_at=None,
            )
        )

        crud.sds_section_update_by_ai.update(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSectionUpdatedByAiUpdate(
                sds_id=sds_id,
                is_updated_section0=prev_section_update.is_updated_section0,  # noqa E501
                is_updated_product=prev_section_update.is_updated_product,  # noqa E501
                is_updated_section1=prev_section_update.is_updated_section1,  # noqa E501
                is_updated_section2_ghs=prev_section_update.is_updated_section2_ghs,  # noqa E501
                is_updated_section2_label=prev_section_update.is_updated_section2_label,  # noqa E501
                is_updated_section3=prev_section_update.is_updated_section3,  # noqa E501
                is_updated_section8=prev_section_update.is_updated_section8,  # noqa E501
                is_updated_section8_acgih=prev_section_update.is_updated_section8_acgih,  # noqa E501
                is_updated_section8_jsoh=prev_section_update.is_updated_section8_jsoh,  # noqa E501
                is_updated_section8_dnel_dmel=prev_section_update.is_updated_section8_dnel_dmel,  # noqa E501
                is_updated_section9=prev_section_update.is_updated_section9,  # noqa E501
                is_updated_section14=True,  # noqa E501
                is_updated_section15=prev_section_update.is_updated_section15,  # noqa E501
            ),
        )

        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/{sds_id}/product/section15")
def create_sdses_section15(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    body: List[schemas.SdsSection15Create] = Body(default=[]),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(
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
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 一次チェックが開始したら、それ以降は変更できない
        if prev_sds.status_id >= StatusId.FIRST_CHECK_PROCESSING:
            return JSONResponse(status_code=400, content="Bad Request",)

        prev_section_update = crud.sds_section_update_by_ai.get(
            db=db,
            sds_id=sds_id,
        )
        if prev_section_update is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        if prev_section_update.is_updated_section15 is True:
            return JSONResponse(status_code=400, content="Bad Request",)

        sds_products = crud.sds_section.get_sds_products(
            db=db,
            uuid=sds_id,
        )

        crud.sds_section.create_section15(
            db=db,
            obj_in_list=[
                schemas.SdsSection15Create(
                    sds_id=section15.sds_id,
                    sds_product_id=sds_product.id,
                    law_id=section15.law_id,
                    regulation1_id=section15.regulation1_id,
                    regulation2_id=section15.regulation2_id,
                    regulation3_id=section15.regulation3_id,
                    regulation4_id=section15.regulation4_id,
                    regulation5_id=section15.regulation5_id,
                    applicable=section15.applicable,
                    text=section15.text,
                    material_list=[],
                    deleted_at=None,
                )
                for sds_product in sds_products
                for section15 in body
            ],
        )

        crud.sds_section_update_by_ai.update(
            db=db,
            sds_id=sds_id,
            obj_in=schemas.SdsSectionUpdatedByAiUpdate(
                sds_id=sds_id,
                is_updated_section0=prev_section_update.is_updated_section0,  # noqa E501
                is_updated_product=prev_section_update.is_updated_product,  # noqa E501
                is_updated_section1=prev_section_update.is_updated_section1,  # noqa E501
                is_updated_section2_ghs=prev_section_update.is_updated_section2_ghs,  # noqa E501
                is_updated_section2_label=prev_section_update.is_updated_section2_label,  # noqa E501
                is_updated_section3=prev_section_update.is_updated_section3,  # noqa E501
                is_updated_section8=prev_section_update.is_updated_section8,  # noqa E501
                is_updated_section8_acgih=prev_section_update.is_updated_section8_acgih,  # noqa E501
                is_updated_section8_jsoh=prev_section_update.is_updated_section8_jsoh,  # noqa E501
                is_updated_section8_dnel_dmel=prev_section_update.is_updated_section8_dnel_dmel,  # noqa E501
                is_updated_section9=prev_section_update.is_updated_section9,  # noqa E501
                is_updated_section14=prev_section_update.is_updated_section14,  # noqa E501
                is_updated_section15=True,  # noqa E501
            ),
        )

        db.commit()

        return JSONResponse(content={}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)
