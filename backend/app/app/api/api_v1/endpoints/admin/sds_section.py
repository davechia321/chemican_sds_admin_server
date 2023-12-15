import traceback
from typing import Any

from app import crud, schemas
from app.api import deps
from app.models.user import User

from fastapi import APIRouter, Depends, Form
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

router = APIRouter()


@router.post("/{sds_id}/product", response_model=schemas.SdsProductBase)
def create_sdses_product(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = Form(...),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        product = crud.sds_section.get_sds_product(
            db=db,
            id=sds_product_id,
            has_section1=True,
            has_section2=True,
            has_section3=True,
            has_section8_acgih=True,
            has_section8_jsoh=True,
            has_section8_dnel_dmel=True,
            has_section9=True,
            has_section15=True,
        )
        sds_in = schemas.sds_product.SdsProductCreate(
            name="追加された製品",
            sds_id=sds_id,
            deleted_at=None,
            sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                id=0,
                sds_id=sds_id,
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
                deleted_at=product.sds_section2_label.deleted_at,
            ),
            sds_section2_list=[
                schemas.SdsSection2Create(
                    id=0,
                    sds_id=sds_id,
                    sds_product_id=0,
                    item_id=section2.item_id,
                    category_id=section2.category_id,
                    sds_section2_hazard_list=[
                        schemas.SdsSection2HazardCreate(
                            id=0,
                            sds_id=sds_id,
                            sds_section2_id=0,
                            hazard_id=hazard.hazard_id,
                            deleted_at=None,
                        )
                        for hazard in section2.sds_section2_hazard_list
                    ],
                    deleted_at=None,
                )
                for j, section2 in enumerate(product.sds_section2_list)
            ],
            sds_section3=schemas.sds_section3.SdsSection3Create(
                sds_id=sds_id,
                sds_product_id=0,
                composition_id=0,
                deleted_at=None,
                material_list=[
                    schemas.sds_section3.SdsSection3MaterialCreate(
                        sds_id=sds_id,
                        material_name=section3.material_name,
                        concentration=section3.concentration,
                        encs_number=section3.encs_number,
                        ishl_number=section3.ishl_number,
                        concentration_inequality_sign=section3.concentration_inequality_sign,  # noqa E501
                        concentration_unit=section3.concentration_unit,
                        concentration_min=section3.concentration_min,
                        concentration_max=section3.concentration_max,
                        deleted_at=None,
                        cas_list=[
                            schemas.sds_section3.SdsSection3CasCreate(
                                id=None,
                                sds_id=sds_id,
                                sds_section3_material_id=None,
                                cas_number=cas.cas_number,
                                deleted_at=None,
                            )
                            for cas in section3.cas_list
                        ],
                    )
                    for section3 in product.sds_section3.material_list
                ]
            ),
            sds_section1_importers=[
                schemas.sds_section1.SdsSection1ImporterCreate(
                    sds_id=sds_id,
                    sds_product_id=0,
                    name=importer.name,
                    address=importer.address,
                    phone=importer.phone,
                    email=importer.email,
                    deleted_at=None,
                )
                for importer in product.sds_section1_importers
            ],
            sds_section1_manufacturers=[
                schemas.sds_section1.SdsSection1ManufacturerCreate(
                    sds_id=sds_id,
                    sds_product_id=0,
                    name=manufacturer.name,
                    address=manufacturer.address,
                    phone=manufacturer.phone,
                    email=manufacturer.email,
                    deleted_at=None,
                )
                for manufacturer in product.sds_section1_manufacturers
            ],
            sds_section8_jsoh_list=[
                schemas.sds_section8.SdsSection8JSOHCreate(
                    id=None,
                    sds_id=sds_id,
                    sds_product_id=None,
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
                    deleted_at=None,
                    material_list=[
                        schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                            id=None,
                            sds_id=sds_id,
                            sds_section8_jsoh_id=None,
                            deleted_at=None,
                            material_name=material.material_name,
                            cas_list=[
                                schemas.sds_section8.SdsSection8JSOHCasCreate(
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section8_jsoh_material_id=None,
                                    cas_number=cas.cas_number,
                                    deleted_at=None,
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
                schemas.sds_section8.SdsSection8DNELDMELCreate(
                    sds_id=sds_id,
                    sds_product_id=None,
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
                    deleted_at=None,
                    material_list=[
                        schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                            sds_id=sds_id,
                            sds_section8_dnel_dmel_id=None,
                            deleted_at=None,
                            material_name=material.material_name,
                            cas_list=[
                                schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                    sds_id=sds_id,
                                    sds_section8_dnel_dmel_material_id=None,
                                    deleted_at=None,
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
                schemas.sds_section8.SdsSection8ACGIHCreate(
                    sds_id=sds_id,
                    sds_product_id=None,
                    category_id=section8.category_id,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    deleted_at=None,
                    material_list=[
                        schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                            sds_id=sds_id,
                            sds_section8_acgih_id=None,
                            material_name=material.material_name,
                            deleted_at=None,
                            cas_list=[
                                schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                    sds_id=sds_id,
                                    sds_section8_acgih_material_id=0,
                                    cas_number=cas.cas_number,
                                    deleted_at=None,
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
                schemas.sds_section9.SdsSection9Create(
                    sds_id=sds_id,
                    sds_product_id=0,
                    condition=section9.condition,
                    flash_point=section9.flash_point,
                    physical_condition=section9.physical_condition,
                    form=section9.form,
                    measurement_method=section9.measurement_method,
                    deleted_at=None,
                )
                for section9 in product.sds_section9_list
            ],
            sds_section9_flash_point_list=[
                schemas.sds_section9.SdsSection9FlashPointCreate(
                    id=0,
                    sds_id=sds_id,
                    sds_product_id=0,
                    flash_point=flash_point.flash_point,
                    flash_point_unit=flash_point.flash_point_unit,
                    flash_point_min=flash_point.flash_point_min,
                    flash_point_max=flash_point.flash_point_max,
                    flash_point_inequality_sign=flash_point.flash_point_inequality_sign,  # noqa E501
                    measurement_method=flash_point.measurement_method,
                    deleted_at=flash_point.deleted_at,
                )
                for flash_point in product.sds_section9_flash_point_list
            ],
            sds_section9_boiling_point_list=[
                schemas.sds_section9.SdsSection9BoilingPointCreate(
                    id=0,
                    sds_id=sds_id,
                    sds_product_id=0,
                    boiling_point=boiling_point.boiling_point,
                    boiling_point_unit=boiling_point.boiling_point_unit,
                    boiling_point_min=boiling_point.boiling_point_min,
                    boiling_point_max=boiling_point.boiling_point_max,
                    boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,  # noqa E501
                    measurement_method=boiling_point.measurement_method,
                    deleted_at=boiling_point.deleted_at,
                )
                for boiling_point in product.sds_section9_boiling_point_list
            ],
            sds_section15_list=[
                schemas.sds_section15.SdsSection15Create(
                    id=None,
                    sds_id=sds_id,
                    sds_product_id=0,
                    applicable=section15.applicable,
                    law_id=section15.law_id,
                    regulation1_id=section15.regulation1_id,
                    regulation2_id=section15.regulation2_id,
                    regulation3_id=section15.regulation3_id,
                    regulation4_id=section15.regulation4_id,
                    regulation5_id=section15.regulation5_id,
                    material_list=[
                        schemas.sds_section15.SdsSection15MaterialCreate(
                            id=None,
                            sds_id=sds_id,
                            sds_section15_id=None,
                            material_name=material.material_name,
                            cas_list=[
                                schemas.sds_section15.SdsSection15CasCreate(
                                    id=None,
                                    sds_id=sds_id,
                                    sds_section15_material_id=None,
                                    cas_number=cas.cas_number,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section15.material_list
                    ],
                )
                for section15 in product.sds_section15_list
            ],
        )

        product = crud.sds_section.create_product(
            db=db, sds_id=sds_id, obj_in=sds_in)

        db.refresh(product)
        db.commit()

        return JSONResponse(content=jsonable_encoder(product), status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section1/importer",
    response_model=schemas.SdsSection1ImporterCreate,
)
def create_sdses_section1_importer(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        importer = crud.sds_section.create_section1_importers(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id,
        )

        db.refresh(importer)
        db.commit()

        return JSONResponse(
            content=jsonable_encoder(importer),
            status_code=200,
        )

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section1/manufacturer",
    response_model=schemas.SdsSection1ManufacturerCreate,
)
def create_sdses_section1_manufacturer(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        manufacturer = crud.sds_section.create_section1_manufacturers(
            db=db, sds_id=sds_id, sds_product_id=sds_product_id,
        )

        db.refresh(manufacturer)
        db.commit()

        return JSONResponse(
            content=jsonable_encoder(manufacturer),
            status_code=200,
        )

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post(
    "/{sds_id}/product/{sds_product_id}/section3/{sds_section3_id}",  # noqa E501
    response_model=schemas.SdsSection3MaterialCreate,
)
def create_sdses_section3_material(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_product_id: int = 0,
    sds_section3_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        material = crud.sds_section.create_section3_material(
            db=db,
            sds_id=sds_id,
            sds_section3_id=sds_section3_id,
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
    "/{sds_id}/product/{sds_product_id}/section3/{sds_section3_id}/material/{sds_section3_material_id}/cas",  # noqa E501
    response_model=schemas.SdsSection3CasCreate,
)
def create_sdses_section3_cas(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_section3_id: int = 0,
    sds_section3_material_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        cas = crud.sds_section.create_section3_cas(
            db=db,
            sds_id=sds_id,
            sds_section3_material_id=sds_section3_material_id,
        )

        db.commit()
        db.refresh(cas)

        return JSONResponse(content=cas, status_code=200)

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
