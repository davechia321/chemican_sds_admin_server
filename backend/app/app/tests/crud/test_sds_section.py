from app import crud, schemas
from app.constant.enum import Section2GHSItemId

from sqlalchemy.orm import Session


def test_create_sds_products(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    crud.sds_section.create_sds_products(
        db=db,
        list_obj_in=[schemas.SdsProductCreate(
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
                    item_id=item_id,
                    category_id=1000000 + item_id,
                    sds_section2_hazard_list=[],
                )
                for item_id in Section2GHSItemId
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
        )],
    )
    db.commit()

    sds_products = crud.sds_section.get_sds_products(
        db=db, uuid=create_sds_second_check_done.uuid
    )

    assert (
        len(sds_products) == len(create_sds_second_check_done.sds_products) + 1
    )
