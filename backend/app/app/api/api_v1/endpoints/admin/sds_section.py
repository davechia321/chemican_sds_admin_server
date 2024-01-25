from datetime import datetime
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

from fastapi import APIRouter, Depends, Form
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
                admin_note=prev_sds.admin_note,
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


@router.post(
    "/{sds_id}/section8", response_model=schemas.SdsSection8Create,
)
def create_sdses_section8(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        section8 = crud.sds_section.create_section8(db=db, sds_id=sds_id)

        db.refresh(section8)
        db.commit()

        return JSONResponse(content=section8, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/acgih",
    response_model=schemas.SdsSection8ACGIHCreate,
)
def create_sdses_section8_acgih(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        section8 = crud.sds_section.create_section8_acgih(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id,
        )

        db.refresh(section8)
        db.commit()

        return JSONResponse(content=section8, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/acgih/{section8_acgih_id}/material",  # noqa E501
    response_model=schemas.SdsSection8ACGIHMaterialCreate,
)
def create_sdses_section8_acgih_material(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section8_acgih_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        material = crud.sds_section.create_section8_acgih_material(
            db=db, sds_id=sds_id, sds_section8_acgih_id=section8_acgih_id,
        )

        db.refresh(material)
        db.commit()

        return JSONResponse(content=material, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/acgih/{section8_acgih_id}/material/{material_id}/cas",  # noqa E501
    response_model=schemas.SdsSection8ACGIHCasCreate,
)
def create_sdses_section8_acgih_cas(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    material_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        cas = crud.sds_section.create_section8_acgih_cas(
            db=db, sds_id=sds_id, sds_section8_acgih_material_id=material_id,
        )

        db.refresh(cas)
        db.commit()

        return JSONResponse(content=cas, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/jsoh",
    response_model=schemas.SdsSection8JSOHCreate,
)
def create_sdses_section8_jsoh(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        section8 = crud.sds_section.create_section8_jsoh(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id,
        )

        db.refresh(section8)
        db.commit()

        return JSONResponse(content=section8, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/jsoh/{section8_jsoh_id}/material",  # noqa E501
    response_model=schemas.SdsSection8JSOHMaterialCreate,
)
def create_sdses_section8_jsoh_material(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section8_jsoh_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        material = crud.sds_section.create_section8_jsoh_material(
            db=db, sds_id=sds_id, sds_section8_jsoh_id=section8_jsoh_id,
        )

        db.refresh(material)
        db.commit()

        return JSONResponse(content=material, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/jsoh/{section8_jsoh_id}/material/{material_id}/cas",  # noqa E501
    response_model=schemas.SdsSection8JSOHCasCreate,
)
def create_sdses_section8_jsoh_cas(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    material_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        cas = crud.sds_section.create_section8_jsoh_cas(
            db=db, sds_id=sds_id, sds_section8_jsoh_material_id=material_id,
        )

        db.refresh(cas)
        db.commit()

        return JSONResponse(content=cas, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/dnel_dmel",
    response_model=schemas.SdsSection8DNELDMELCreate,
)
def create_sdses_section8_dnel_dmel(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        section8 = crud.sds_section.create_section8_dnel_dmel(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id,
        )

        db.refresh(section8)
        db.commit()

        return JSONResponse(content=section8, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/dnel_dmel/{section8_dnel_dmel_id}/material",  # noqa E501
    response_model=schemas.SdsSection8DNELDMELMaterialCreate,
)
def create_sdses_section8_dnel_dmel_material(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    section8_dnel_dmel_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        material = crud.sds_section.create_section8_dnel_dmel_material(
            db=db, sds_id=sds_id, sds_section8_dnel_dmel_id=section8_dnel_dmel_id,  # noqa E501
        )

        db.refresh(material)
        db.commit()

        return JSONResponse(content=material, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section8/dnel_dmel/{section8_dnel_dmel_id}/material/{material_id}/cas",  # noqa E501
    response_model=schemas.SdsSection8DNELDMELCasCreate,
)
def create_sdses_section8_dnel_dmel_cas(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    material_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        cas = crud.sds_section.create_section8_dnel_dmel_cas(
            db=db, sds_id=sds_id, sds_section8_dnel_dmel_material_id=material_id,  # noqa E501
        )

        db.refresh(cas)
        db.commit()

        return JSONResponse(content=cas, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section9",
    response_model=schemas.SdsSection9Create,
)
def create_sdses_section9(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        section9 = crud.sds_section.create_section9(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id
        )

        db.refresh(section9)
        db.commit()

        return JSONResponse(content=section9, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section15",
    response_model=schemas.SdsSection15Create,
)
def create_sdses_section15(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    applicable: int = Form(default=0),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        section15 = crud.sds_section.create_section15(
            db=db,
            sds_id=sds_id,
            sds_product_id=sds_product_id,
            applicable=bool(applicable),
        )

        db.refresh(section15)
        db.commit()

        return JSONResponse(content=section15, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section15/{sds_section15_id}/material",
    response_model=schemas.SdsSection15MaterialCreate,
)
def create_sdses_section15_material(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    sds_section15_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        material = crud.sds_section.create_section15_material(
            db=db, sds_id=sds_id, sds_section15_id=sds_section15_id
        )

        db.refresh(material)
        db.commit()

        return JSONResponse(content=material, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section15/{sds_section15_id}/material/{sds_section15_material_id}/cas",  # noqa E501
    response_model=schemas.SdsSection15CasCreate,
)
def create_sdses_section15_cas(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    sds_section15_id: int = 0,
    sds_section15_material_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        cas = crud.sds_section.create_section15_cas(
            db=db, sds_id=sds_id, sds_section15_material_id=sds_section15_material_id  # noqa E501
        )

        db.refresh(cas)
        db.commit()

        return JSONResponse(content=cas, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)
