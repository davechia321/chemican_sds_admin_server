from datetime import datetime, timedelta, timezone
from typing import Optional

import pytest
import uuid
from app import crud
from app.constant.enum import Section2GHSCategoryId, Section2GHSItemId
from app.models import (Sds, SdsProduct, SdsSection2, SdsSection3,
                        SdsSection3Material, SdsSection3ImpurityMaterial,
                         SdsSection8ACGIH,
                        SdsSection8ACGIHMaterial, SdsSection8DNELDMEL,
                        SdsSection8DNELDMELMaterial, SdsSection8JSOH,
                        SdsSection8JSOHMaterial, SdsSection15,
                        SdsSection15Material, Company,
                        SdsTag, SdsDepartment, SdsAssignee)
from sqlalchemy.orm import Session, subqueryload


def test_get_sds(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    sds: Optional[Sds] = crud.sds.get_sds(
        db,
        uuid=create_sds_second_check_done.uuid,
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
        has_sds_type=True,
    )
    if sds is None:
        raise Exception("sds is None")

    assert sds.id == create_sds_second_check_done.id
    assert sds.uuid == create_sds_second_check_done.uuid
    assert sds.name == create_sds_second_check_done.name
    assert sds.replaced_name == create_sds_second_check_done.replaced_name
    assert sds.timestamp == create_sds_second_check_done.timestamp
    assert sds.company_id == create_sds_second_check_done.company_id
    assert sds.updated_by == create_sds_second_check_done.updated_by
    assert sds.published_at == create_sds_second_check_done.published_at
    assert sds.revised_at == create_sds_second_check_done.revised_at
    assert sds.note == create_sds_second_check_done.note
    assert sds.admin_note == create_sds_second_check_done.admin_note
    assert sds.deleted_at is None

    assert sds.status_id == create_sds_second_check_done.status_id

    if sds.sds_products[0].sds_section2_label is None:
        raise Exception("sds_section2_label is None")
    assert (
        sds.sds_products[0].sds_section2_label.bomb
        == create_sds_second_check_done.sds_products[0].sds_section2_label.bomb
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire
        == create_sds_second_check_done.sds_products[0].sds_section2_label.fire
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire_circle
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.fire_circle
    )
    assert (
        sds.sds_products[0].sds_section2_label.gas
        == create_sds_second_check_done.sds_products[0].sds_section2_label.gas
    )
    assert (
        sds.sds_products[0].sds_section2_label.corrosion
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.corrosion
    )
    assert (
        sds.sds_products[0].sds_section2_label.toxic
        == create_sds_second_check_done.sds_products[0].sds_section2_label.toxic
    )
    assert (
        sds.sds_products[0].sds_section2_label.exclamation
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.exclamation
    )
    assert (
        sds.sds_products[0].sds_section2_label.health
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.health
    )
    assert (
        sds.sds_products[0].sds_section2_label.environment
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.environment
    )
    assert (
        sds.sds_products[0].sds_section2_label.signal_words
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.signal_words
    )
    assert (
        sds.sds_products[0].sds_section2_label.signal_word_id
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.signal_word_id
    )

    sds.sds_products[0].sds_section2_list.sort(key=lambda x: x.item_id)
    for j, section2 in enumerate(sds.sds_products[0].sds_section2_list):
        assert section2.item_id == Section2GHSItemId.EXPLOSIVES + 1000 * j
        assert section2.category_id == Section2GHSCategoryId.EXPLOSIVES_UNSTABLE_EXPLOSIVE + 1000 * j

    assert len(sds.sds_section8_list) == 1

    assert len(sds.sds_products) == 1
    for j, product in enumerate(sds.sds_products):
        assert len(product.sds_section1_importers) == 1
        assert len(product.sds_section1_manufacturers) == 1
        assert len(product.sds_section3.material_list) == 1
        for k, material in enumerate(product.sds_section3.material_list):
            assert len(material.cas_list) == 1

        assert len(product.sds_section3.impurity_list) == 1
        for k, impurity in enumerate(product.sds_section3.impurity_list):
            assert len(impurity.cas_list) == 1

        assert len(product.sds_section8_acgih_list) == 1
        assert len(product.sds_section8_jsoh_list) == 1
        assert len(product.sds_section8_dnel_dmel_list) == 1
        assert len(product.sds_section9_list) == 2
        assert len(product.sds_section9_flash_point_list) == 3
        assert len(product.sds_section9_boiling_point_list) == 3

    assert (
        sds.sds_section14.un_number_list
        == create_sds_second_check_done.sds_section14.un_number_list
    )


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_delete_company_sds(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_assort_done,
    teardown,
) -> None:
    JST = timezone(timedelta(hours=+9), 'JST')
    crud.sds.delete_company_sdses(
        db=db,
        company_id=create_company.uuid,
        deleted_at=datetime.now(JST),
    )
    db.commit()

    query = db.query(Sds).filter(Sds.company_id == create_company.uuid)
    query = query.options(subqueryload(Sds.sds_products))
    query = query.options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section1_importers,)
    ).options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section1_manufacturers,)
    )
    query = (
        query
        .options(subqueryload(Sds.sds_products, SdsProduct.sds_section2_label))
        .options(
            subqueryload(Sds.sds_products, SdsProduct.sds_section2_list).options(
                subqueryload(SdsSection2.sds_section2_hazard_list)
            )
        )
    )
    query = query.options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section3).options(
            subqueryload(SdsSection3.material_list).options(
                subqueryload(SdsSection3Material.cas_list)
            ),
            subqueryload(SdsSection3.impurity_list).options(
                subqueryload(SdsSection3ImpurityMaterial.cas_list)
            )
        )
    )
    query = query.options(subqueryload(Sds.sds_section8_list))
    query = query.options(
        subqueryload(
            Sds.sds_products, SdsProduct.sds_section8_acgih_list
        ).options(
            subqueryload(SdsSection8ACGIH.material_list).options(
                subqueryload(SdsSection8ACGIHMaterial.cas_list)
            )
        )
    )
    query = query.options(
        subqueryload(
            Sds.sds_products, SdsProduct.sds_section8_jsoh_list
        ).options(
            subqueryload(SdsSection8JSOH.material_list).options(
                subqueryload(SdsSection8JSOHMaterial.cas_list)
            )
        )
    )
    query = query.options(
        subqueryload(
            Sds.sds_products, SdsProduct.sds_section8_dnel_dmel_list
        ).options(
            subqueryload(SdsSection8DNELDMEL.material_list).options(
                subqueryload(SdsSection8DNELDMELMaterial.cas_list)
            )
        )
    )
    query = query.options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section9_list)
    ).options(
        subqueryload(Sds.sds_products,
                     SdsProduct.sds_section9_flash_point_list)
    ).options(
        subqueryload(Sds.sds_products,
                     SdsProduct.sds_section9_boiling_point_list)
    )
    query = query.options(subqueryload(Sds.sds_section14))
    query = query.options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section15_list).options(
            subqueryload(SdsSection15.material_list).options(
                subqueryload(SdsSection15Material.cas_list)
            )
        )
    )
    sdses = query.all()
    for sds in sdses:
        assert sds.deleted_at is not None
        assert sds.sds_section14.deleted_at is not None
        for section8 in sds.sds_section8_list:
            assert section8.deleted_at is not None
        for product in sds.sds_products:
            assert product.deleted_at is not None
            assert product.sds_section2_label.deleted_at is not None
            for section2 in product.sds_section2_list:
                assert section2.deleted_at is not None
            for section1 in product.sds_section1_importers:
                assert section1.deleted_at is not None
            for section1 in product.sds_section1_manufacturers:
                assert section1.deleted_at is not None

            assert product.sds_section3.deleted_at is not None

            for material in product.sds_section3.material_list:
                assert material.deleted_at is not None
                for cas in material.cas_list:
                    assert cas.deleted_at is not None
            for material in product.sds_section3.impurity_list:
                assert material.deleted_at is not None
                for cas in material.cas_list:
                    assert cas.deleted_at is not None
            for section8_acgih in product.sds_section8_acgih_list:
                assert section8_acgih.deleted_at is not None
                for material in section8_acgih.material_list:
                    assert material.deleted_at is not None
                    for cas in material.cas_list:
                        assert cas.deleted_at is not None
            for section8_jsoh in product.sds_section8_jsoh_list:
                assert section8_jsoh.deleted_at is not None
                for material in section8_jsoh.material_list:
                    assert material.deleted_at is not None
                    for cas in material.cas_list:
                        assert cas.deleted_at is not None
            for section8_dnel_dmel in product.sds_section8_dnel_dmel_list:
                assert section8_dnel_dmel.deleted_at is not None
                for material in section8_dnel_dmel.material_list:
                    assert material.deleted_at is not None
                    for cas in material.cas_list:
                        assert cas.deleted_at is not None
            for section9 in product.sds_section9_list:
                assert section9.deleted_at is not None
                for flash_point in section9.flash_point_list:
                    assert flash_point.deleted_at is not None
                for boiling_point in section9.boiling_point_list:
                    assert boiling_point.deleted_at is not None
            for section15 in product.sds_section15_list:
                assert section15.deleted_at is not None
                for material in section15.material_list:
                    assert material.deleted_at is not None
                    for cas in material.cas_list:
                        assert cas.deleted_at is not None


"""
def test_sds_revision_copy_fields(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_company_tags,
    create_departments,
    teardown,
) -> None:
    source_sds = db.query(Sds).filter_by(uuid=create_sds_second_check_done.uuid).first()
    source_sds.revision_group_uuid = str(uuid.uuid4())
    source_sds.product_code_list = [1, 2, 3]

    source2_note = "source2 note"
    source2_sds = Sds(
        **{
            k: v
            for k, v in source_sds.__dict__.items()
            if k not in (
                "_sa_instance_state",
                "uuid",
                "note",
                "product_code_list"
            )
        },
        uuid=str(uuid.uuid4()),
        note=source2_note,
        product_code_list=[4, 2, 1]
    )
    db.add(source2_sds)

    new_note = "target note"
    target_sds = Sds(
        **{
            k: v
            for k, v in source_sds.__dict__.items()
            if k not in (
                "_sa_instance_state",
                "uuid",
                "note",
                "product_code_list",
            )
        },
        uuid=str(uuid.uuid4()),
        note=new_note,
        product_code_list=[7, 7, 7]
    )
    db.add(target_sds)

    company = db.query(Company).filter_by(uuid=source_sds.company_id).first()
    company.sds_revision_copy_fields = {
        "note": True,
        "departments": True,
        "tags": True,
        "sds_assignees": True,
        "product_code_list": True,
    }

    db.add_all([
        SdsTag(sds_id=source_sds.uuid, tag_id=tag.id, company_id=source_sds.company_id)
        for tag in create_company_tags
    ])
    db.add_all([
        SdsDepartment(sds_id=source_sds.uuid, department_id=department.uuid)
        for department in create_departments
    ])
    db.add_all([
        SdsAssignee(sds_id=source_sds.uuid, user_id=user.uuid)
        for user in [create_user]
    ])
    db.flush()

    crud.sds.apply_revision_copy_fields(db=db, company_id=source_sds.company_id, target_sds=target_sds)

    source_sds = (
        db.query(Sds)
        .filter_by(uuid=source_sds.uuid)
        .options(
            subqueryload(Sds.sds_assignees),
            subqueryload(Sds.tags),
            subqueryload(Sds.departments),
        )
        .populate_existing()
        .first()
    )

    copied = (
        db.query(Sds)
        .filter_by(uuid=target_sds.uuid)
        .options(
            subqueryload(Sds.sds_assignees),
            subqueryload(Sds.tags),
            subqueryload(Sds.departments),
        )
        .populate_existing()
        .first()
    )

    assert copied.note == f"{new_note}\n\n{source_sds.name} の備考欄からコピー\n{source_sds.note}\n\n{source2_sds.name} の備考欄からコピー\n{source2_sds.note}"

    assert len(copied.tags) != 0
    assert {t.id for t in source_sds.tags} == {t.id for t in copied.tags}

    assert len(copied.sds_assignees) != 0
    assert {a.user_id for a in source_sds.sds_assignees} == {a.user_id for a in copied.sds_assignees}

    assert len(copied.departments) != 0
    assert {d.uuid for d in source_sds.departments} == {d.uuid for d in copied.departments}

    assert len(copied.product_code_list) == 5
    assert (
        set(source_sds.product_code_list or []) |
        set(source2_sds.product_code_list or []) |
        set(target_sds.product_code_list or [])
    ) == set(copied.product_code_list or [])

    # test sds_revision_copy_fields set to False
    company.sds_revision_copy_fields = {
        "note": False,
        "departments": False,
        "tags": False,
        "sds_assignees": False,
        "product_code_list": False,
    }

    no_copy_target_note = "target note"
    no_copy_target_sds = Sds(
        **{
            k: v
            for k, v in source_sds.__dict__.items()
            if k not in (
                "_sa_instance_state",
                "uuid",
                "note",
                "sds_assignees",
                "product_code_list",
                "tags",
                "departments"
            )
        },
        uuid=str(uuid.uuid4()),
        note=no_copy_target_note
    )
    db.add(no_copy_target_sds)
    db.flush()
    crud.sds.apply_revision_copy_fields(db=db, company_id=source_sds.company_id, target_sds=no_copy_target_sds)
    no_copy_target_sds = (
        db.query(Sds)
        .filter_by(uuid=no_copy_target_sds.uuid)
        .options(
            subqueryload(Sds.sds_assignees),
            subqueryload(Sds.tags),
            subqueryload(Sds.departments),
        )
        .populate_existing()
        .first()
    )

    # should be untouched
    assert no_copy_target_sds.note == no_copy_target_note
    assert no_copy_target_sds.departments == []
    assert no_copy_target_sds.tags == []
    assert no_copy_target_sds.sds_assignees == []
    assert no_copy_target_sds.product_code_list == []
"""
