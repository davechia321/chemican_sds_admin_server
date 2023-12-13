from app import crud, schemas
from app.constant.enum import Section2GHSItemId

from sqlalchemy.orm import Session


def test_create_product(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    crud.sds_section.create_product(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        obj_in=schemas.SdsProductCreate(
            sds_id=create_sds_second_check_done.uuid,
            name="test",
            sds_section2_label=schemas.SdsSection2LabelCreate(
                sds_id=create_sds_second_check_done.uuid,
                sds_product_id=0,
                id=0,
                bomb=True,
                fire=True,
                fire_circle=True,
                gas=True,
                toxic=True,
                corrosion=True,
                exclamation=True,
                health=True,
                environment=True,
                signal_words="",
                deleted_at=None,
            ),
            sds_section2_list=[
                schemas.sds_section2.SdsSection2Create(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    item_id=j,
                    category_id=1000000 + j,
                    sds_section2_hazard_list=[],
                )
                for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
            ],
            sds_section3=schemas.SdsSection3Create(
                id=0,
                sds_id=create_sds_second_check_done.uuid,
                sds_product_id=0,
                composition_id=100,
                deleted_at=None,
                material_list=[],
            ),
            sds_section9_list=[],
            sds_section1_manufacturers=[],
            sds_section1_importers=[],
            sds_section8_acgih_list=[],
            sds_section8_dnel_dmel_list=[],
            sds_section8_jsoh_list=[],
            sds_section15_list=[],
            deleted_at=None,
        ),
    )
    db.commit()

    sds_products = crud.sds_section.get_sds_products(
        db=db, uuid=create_sds_second_check_done.uuid
    )

    assert (
        len(sds_products) == len(create_sds_second_check_done.sds_products) + 1
    )


def test_create_section3_cas(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    prev_section3_cas = crud.sds_section.get_sds_section3_cas(
        db=db, uuid=create_sds_second_check_done.uuid,
    )
    prev = len(prev_section3_cas)
    crud.sds_section.create_section3_cas(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_section3_material_id=create_sds_second_check_done.sds_products[
            0].sds_section3.material_list[0].id,
    )
    db.commit()

    next_section3 = crud.sds_section.get_sds_section3_cas(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section3) == prev + 1


def test_create_section8(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    prev_section8 = crud.sds_section.get_sds_section8(
        db=db, uuid=create_sds_second_check_done.uuid,
    )
    prev = len(prev_section8)
    crud.sds_section.create_section8(
        db=db, sds_id=create_sds_second_check_done.uuid,
    )
    db.commit()

    next_section8 = crud.sds_section.get_sds_section8(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section8) == prev + 1


def test_create_section8_acgih(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    prev_section8_acgih = crud.sds_section.get_sds_section8_acgih(
        db=db, uuid=create_sds_second_check_done.uuid,
    )
    prev = len(prev_section8_acgih)
    crud.sds_section.create_section8_acgih(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_product_id=create_sds_second_check_done.sds_products[0].id,
    )
    db.commit()

    next_section8 = crud.sds_section.get_sds_section8_acgih(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section8) == prev + 1


def test_create_section8_acgih_material(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    prev_section8_acgih_material_list = crud.sds_section.get_sds_section8_acgih_material(
        db=db, uuid=create_sds_second_check_done.uuid,
    )
    prev = len(prev_section8_acgih_material_list)
    crud.sds_section.create_section8_acgih_material(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_section8_acgih_id=create_sds_second_check_done.sds_products[0]
        .sds_section8_acgih_list[0]
        .id,
    )
    db.commit()

    next_section8_material_list = crud.sds_section.get_sds_section8_acgih_material(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section8_material_list) == prev + 1


def test_create_section8_acgih_cas(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    prev_section8_acgih_cas_list = crud.sds_section.get_sds_section8_acgih_cas(
        db=db, uuid=create_sds_second_check_done.uuid,
    )
    prev = len(prev_section8_acgih_cas_list)
    crud.sds_section.create_section8_acgih_cas(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_section8_acgih_material_id=(
            create_sds_second_check_done.sds_products[0]
            .sds_section8_acgih_list[0]
            .material_list[0]
            .id,
        ),
    )
    db.commit()

    next_section8_cas_list = crud.sds_section.get_sds_section8_acgih_cas(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section8_cas_list) == prev + 1


def test_create_section8_jsoh(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    prev_section8_jsoh = crud.sds_section.get_sds_section8_jsoh(
        db=db, uuid=create_sds_second_check_done.uuid,
    )
    prev = len(prev_section8_jsoh)
    crud.sds_section.create_section8_jsoh(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_product_id=create_sds_second_check_done.sds_products[0].id,
    )
    db.commit()

    next_section8 = crud.sds_section.get_sds_section8_jsoh(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section8) == prev + 1


def test_create_section8_jsoh_material(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    prev_section8_jsoh_material_list = crud.sds_section.get_sds_section8_jsoh_material(
        db=db, uuid=create_sds_second_check_done.uuid,
    )
    prev = len(prev_section8_jsoh_material_list)
    crud.sds_section.create_section8_jsoh_material(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_section8_jsoh_id=create_sds_second_check_done.sds_products[0]
        .sds_section8_jsoh_list[0]
        .id,
    )
    db.commit()

    next_section8_material_list = crud.sds_section.get_sds_section8_jsoh_material(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section8_material_list) == prev + 1


def test_create_section8_jsoh_cas(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    prev_section8_jsoh_cas_list = crud.sds_section.get_sds_section8_jsoh_cas(
        db=db, uuid=create_sds_second_check_done.uuid,
    )
    prev = len(prev_section8_jsoh_cas_list)
    crud.sds_section.create_section8_jsoh_cas(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_section8_jsoh_material_id=create_sds_second_check_done.sds_products[
            0
        ]
        .sds_section8_jsoh_list[0]
        .material_list[0]
        .id,
    )
    db.commit()

    next_section8_cas_list = crud.sds_section.get_sds_section8_jsoh_cas(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section8_cas_list) == prev + 1


def test_create_section8_dnel_dmel(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    prev_section8_dnel_dmel = crud.sds_section.get_sds_section8_dnel_dmel(
        db=db, uuid=create_sds_second_check_done.uuid,
    )
    prev = len(prev_section8_dnel_dmel)
    crud.sds_section.create_section8_dnel_dmel(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_product_id=create_sds_second_check_done.sds_products[0].id,
    )
    db.commit()

    next_section8 = crud.sds_section.get_sds_section8_dnel_dmel(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section8) == prev + 1


def test_create_section8_dnel_dmel_material(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    prev_section8_dnel_dmel_material_list = crud.sds_section.get_sds_section8_dnel_dmel_material(
        db=db, uuid=create_sds_second_check_done.uuid,
    )
    prev = len(prev_section8_dnel_dmel_material_list)
    crud.sds_section.create_section8_dnel_dmel_material(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_section8_dnel_dmel_id=create_sds_second_check_done.sds_products[0]
        .sds_section8_dnel_dmel_list[0]
        .id,
    )
    db.commit()

    next_section8_material_list = crud.sds_section.get_sds_section8_dnel_dmel_material(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section8_material_list) == prev + 1


def test_create_section8_dnel_dmel_cas(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    prev_section8_dnel_dmel_cas_list = crud.sds_section.get_sds_section8_dnel_dmel_cas(
        db=db, uuid=create_sds_second_check_done.uuid,
    )
    prev = len(prev_section8_dnel_dmel_cas_list)
    crud.sds_section.create_section8_dnel_dmel_cas(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_section8_dnel_dmel_material_id=create_sds_second_check_done.sds_products[
            0
        ]
        .sds_section8_dnel_dmel_list[0]
        .material_list[0]
        .id,
    )
    db.commit()

    next_section8_cas_list = crud.sds_section.get_sds_section8_dnel_dmel_cas(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section8_cas_list) == prev + 1


def test_create_section9(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    prev_section9 = crud.sds_section.get_sds_section9(
        db=db, uuid=create_sds_second_check_done.uuid,
    )
    prev = len(prev_section9)
    crud.sds_section.create_section9(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_product_id=create_sds_second_check_done.sds_products[0].id,
    )
    db.commit()

    next_section9 = crud.sds_section.get_sds_section9(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section9) == prev + 1


def test_create_section15(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    prev_section15 = crud.sds_section.get_sds_section15(
        db=db, uuid=create_sds_second_check_done.uuid,
    )
    prev = len(prev_section15)
    crud.sds_section.create_section15(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_product_id=create_sds_second_check_done.sds_products[0].id,
    )
    db.commit()

    next_section15 = crud.sds_section.get_sds_section15(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section15) == prev + 1


def test_create_section15_material(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    section15 = crud.sds_section.create_section15(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_product_id=create_sds_second_check_done.sds_products[0].id,
    )
    db.commit()

    crud.sds_section.create_section15_material(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_section15_id=section15.id,
    )
    db.commit()

    next_section15 = crud.sds_section.get_sds_section15_material(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section15) == 2


def test_create_section15_cas(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    section15 = crud.sds_section.create_section15(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_product_id=create_sds_second_check_done.sds_products[0].id,
    )
    db.commit()

    material = crud.sds_section.create_section15_material(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_section15_id=section15.id,
    )
    db.commit()

    crud.sds_section.create_section15_cas(
        db=db,
        sds_id=create_sds_second_check_done.uuid,
        sds_section15_material_id=material.id,
    )
    db.commit()

    next_section15 = crud.sds_section.get_sds_section15_cas(
        db=db, uuid=create_sds_second_check_done.uuid,
    )

    assert len(next_section15) == 2
