from datetime import datetime, timezone
from typing import Optional
from types import SimpleNamespace
import uuid

import pytest
from app import crud, schemas, models
from app.constant.enum import (
    PlanId,
    RoleId,
    StatusId,
    Section2GHSItemId,
    Section2GHSCategoryId,
)
from app.core.config import settings
from app.tests.utils.utils import random_email
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_update_sds(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing_nodata,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
) -> None:
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )
    if role_id == RoleId.ADMIN:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
                ],
                None,
                None,
            ),
        )
    elif role_id >= RoleId.ASSISTANT:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
                None,
                None,
            ),
        )
    else:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [],
                None,
                None,
            ),
        )
    data = {
        "note": "test",
        "admin_note": "ダブルチェック時のコメント",
        "status_id": create_sds_first_check_processing_nodata.status_id,
        "published_at": datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": create_sds_first_check_processing_nodata.sds_section14.id,
            "sds_id": create_sds_first_check_processing_nodata.uuid,
            "un_number": "1294|1295",
        },
        "updated_by": admin_uuid,
        "sds_section8_list": [
            {
                "id": 0,
                "sds_id": create_sds_first_check_processing_nodata.uuid,
                "skin_protection": "0",
                "deleted_at": None,
            },
            {
                "id": 0,
                "sds_id": create_sds_first_check_processing_nodata.uuid,
                "skin_protection": "1",
                "deleted_at": None,
            },
        ],
        "products": [
            {
                "id": 0,
                "sds_id": create_sds_first_check_processing_nodata.uuid,
                "name": f"{i}",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "name": f"{i}{j}",
                        "phone": f"{i}{j}",
                        "address": f"{i}{j}",
                        "email": f"{i}{j}",
                        "deleted_at": None,
                    }
                    for j in range(3)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "name": f"{i}{j}",
                        "phone": f"{i}{j}",
                        "address": f"{i}{j}",
                        "email": f"{i}{j}",
                        "deleted_at": None,
                    }
                    for j in range(3)
                ],
                "sds_section2_label": {
                    "id": 0,
                    "sds_id": create_sds_first_check_processing_nodata.uuid,
                    "sds_product_id": 0,
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                    "deleted_at": None,
                },
                "sds_section2_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "deleted_at": None,
                        "item_id": j,
                        "category_id": 9999999,
                        "sds_section2_hazard_list": [
                            {
                                "id": 0,
                                "sds_id": create_sds_first_check_processing_nodata.uuid,
                                "sds_section2_id": 0,
                                "hazard_id": 2000000 + j + k,
                            }
                            for k in range(5) if j in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    }
                    for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                "sds_section3": {
                    "id": 0,
                    "sds_id": create_sds_first_check_processing_nodata.uuid,
                    "sds_product_id": 0,
                    "composition_id": 100,
                    "material_list": [
                        {
                            "id": 0,
                            "sds_id": create_sds_first_check_processing_nodata.uuid,
                            "sds_section3_id": 0,
                            "material_name": f"{i}{j}",
                            "concentration": f"{i}{j}",
                            "concentration_inequality_sign": 9,
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "is_stated": True,
                            "encs_number": f"{i}{j}",
                            "ishl_number": f"{i}{j}",
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": 0,
                                    "sds_id": create_sds_first_check_processing_nodata.uuid,
                                    "sds_section3_material_id": 0,
                                    "cas_number": f"{i}{j}{k}",
                                    "deleted_at": None,
                                }
                                for k in range(3)
                            ],
                        }
                        for j in range(3)
                    ],
                },
                "sds_section8_acgih_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "category_id": 200 + j,
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": f"{i}{j}",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": 0,
                                "sds_id": create_sds_first_check_processing_nodata.uuid,
                                "sds_section8_acgih_id": 0,
                                "material_name": f"{i}{j}{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": 0,
                                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                                        "sds_section8_acgih_material_id": 0,
                                        "cas_number": f"{i}{j}{k}{m}",
                                        "deleted_at": None,
                                    }
                                    for m in range(3)
                                ],
                            }
                            for k in range(3)
                        ],
                    }
                    for j in range(3)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "category_user_id": 200 + j,
                        "category_term_id": 200 + j,
                        "category_dust_route_id": 200 + j,
                        "category_measurement_id": 200 + j,
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": f"{i}{j}",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": 0,
                                "sds_id": create_sds_first_check_processing_nodata.uuid,
                                "sds_section8_dnel_dmel_id": 0,
                                "material_name": f"{i}{j}{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": 0,
                                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                                        "sds_section8_dnel_dmel_material_id": 0,
                                        "cas_number": f"{i}{j}{k}{m}",
                                        "deleted_at": None,
                                    }
                                    for m in range(3)
                                ],
                            }
                            for k in range(3)
                        ],
                    }
                    for j in range(3)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "category_concentration_id": 200 + j,
                        "category_dust_id": 200 + j,
                        "category_dust_respirable_id": 200 + j,
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": f"{i}{j}",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": 0,
                                "sds_id": create_sds_first_check_processing_nodata.uuid,
                                "sds_section8_jsoh_id": 0,
                                "material_name": f"{i}{j}{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": 0,
                                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                                        "sds_section8_jsoh_material_id": 0,
                                        "cas_number": f"{i}{j}{k}{m}",
                                        "deleted_at": None,
                                    }
                                    for m in range(3)
                                ],
                            }
                            for k in range(3)
                        ],
                    }
                    for j in range(3)
                ],
                "sds_section9_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "condition": f"{i}{j}",
                        "flash_point": f"{i}{j}",
                        "physical_condition": f"{i}{j}",
                        "form": f"{i}{j}",
                        "measurement_method": f"{i}{j}",
                        "deleted_at": None,
                    }
                    for j in range(3)
                ],
                "sds_section9_flash_point_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "flash_point": f"{i}{j}",
                        "unit_id": 100,
                        "flash_point_min": j,
                        "flash_point_max": j,
                        "flash_point_inequality_sign": j,
                        "measurement_method": f"{i}{j}",
                    }
                    for j in range(3)
                ],
                "sds_section9_boiling_point_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "boiling_point": f"{i}{j}",
                        "unit_id": 100,
                        "boiling_point_min": j,
                        "boiling_point_max": j,
                        "boiling_point_inequality_sign": j,
                        "measurement_method": f"{i}{j}",
                    }
                    for j in range(3)
                ],
                "sds_section15_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "law_id": 100000000,
                        "regulation1_id": 200000000,
                        "regulation2_id": 200000000,
                        "regulation3_id": 200000000,
                        "regulation4_id": 200000000,
                        "regulation5_id": 200000000,
                        "applicable": True,
                        "text": "AI入力",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": 0,
                                "sds_id": create_sds_first_check_processing_nodata.uuid,
                                "sds_section15_id": 0,
                                "material_name": f"{i}{j}{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": 0,
                                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                                        "sds_section15_material_id": 0,
                                        "cas_number": f"{i}{j}{k}{m}",
                                        "deleted_at": None,
                                    }
                                    for m in range(3)
                                ],
                            }
                            for k in range(3)
                        ],
                    }
                    for j in range(3)
                ],
            }
            for i in range(3)
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_first_check_processing_nodata.uuid}",  # noqa
        json=data,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status

    if expected_status != status.HTTP_200_OK:
        return

    sds: Optional[models.Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_first_check_processing_nodata.uuid,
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
        raise ValueError("sds is None")

    assert sds.id == create_sds_first_check_processing_nodata.id
    assert sds.uuid == create_sds_first_check_processing_nodata.uuid
    assert sds.replaced_name == create_sds_first_check_processing_nodata.replaced_name
    assert sds.timestamp == create_sds_first_check_processing_nodata.timestamp
    assert sds.company_id == create_sds_first_check_processing_nodata.company_id
    assert sds.updated_by == admin_uuid
    assert sds.published_at.strftime("%Y-%m-%d") == datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.revised_at.strftime("%Y-%m-%d") == datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.note == data["note"]
    assert sds.admin_note == data["admin_note"]
    assert sds.deleted_at is None

    assert sds.status_id == create_sds_first_check_processing_nodata.status_id

    assert len(sds.sds_section8_list) == 2
    sds.sds_section8_list.sort(key=lambda x: x.id)
    for i, section8 in enumerate(sds.sds_section8_list):
        assert section8.skin_protection == f"{i}"

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == f"{i}"

        assert len(product.sds_section1_importers) == 3
        product.sds_section1_importers.sort(key=lambda x: x.name)
        for j, importer in enumerate(product.sds_section1_importers):
            assert importer.name == f"{i}{j}"
            assert importer.address == f"{i}{j}"
            assert importer.phone == f"{i}{j}"
            assert importer.email == f"{i}{j}"

        assert len(product.sds_section1_manufacturers) == 3
        product.sds_section1_manufacturers.sort(key=lambda x: x.name)
        for j, manufacturer in enumerate(product.sds_section1_manufacturers):
            assert manufacturer.name == f"{i}{j}"
            assert manufacturer.address == f"{i}{j}"
            assert manufacturer.phone == f"{i}{j}"
            assert manufacturer.email == f"{i}{j}"

        product.sds_section2_list.sort(key=lambda x: x.item_id)
        for j, section2 in enumerate(product.sds_section2_list):
            assert section2.item_id == Section2GHSItemId.EXPLOSIVES + 1000 * j
            assert section2.category_id == Section2GHSCategoryId.NOT_CATEGORIZABLE
            section2.sds_section2_hazard_list.sort(key=lambda x: x.hazard_id)
            if section2.item_id in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]:
                assert len(section2.sds_section2_hazard_list) == 5
                for k, hazard in enumerate(section2.sds_section2_hazard_list):
                    assert hazard.hazard_id == 2000000 + section2.item_id + k
            else:
                assert len(section2.sds_section2_hazard_list) == 0

        assert len(product.sds_section3.material_list) == 3
        product.sds_section3.material_list.sort(key=lambda x: x.material_name)
        for j, material in enumerate(product.sds_section3.material_list):
            assert material.material_name == f"{i}{j}"
            assert material.concentration == f"{i}{j}"
            assert material.encs_number == f"{i}{j}"
            assert material.ishl_number == f"{i}{j}"
            assert material.concentration_inequality_sign == 9
            assert material.concentration_unit == "%"
            assert material.concentration_min == 9.5
            assert material.concentration_max == 80.5

            assert len(material.cas_list) == 3
            material.cas_list.sort(key=lambda x: x.cas_number)
            for k, cas in enumerate(material.cas_list):
                assert cas.cas_number == f"{i}{j}{k}"

        assert len(product.sds_section8_acgih_list) == 3
        for j, section8 in enumerate(product.sds_section8_acgih_list):
            assert section8.category_id == 200 + j
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == f"{i}{j}"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert material.material_name == f"{i}{j}{k}"
                material.cas_list.sort(key=lambda x: x.id)
                for m, cas in enumerate(material.cas_list):
                    assert cas.cas_number == f"{i}{j}{k}{m}"

        assert len(product.sds_section8_dnel_dmel_list) == 3
        for j, section8 in enumerate(product.sds_section8_dnel_dmel_list):
            assert section8.category_user_id == 200 + j
            assert section8.category_term_id == 200 + j
            assert section8.category_dust_route_id == 200 + j
            assert section8.category_measurement_id == 200 + j
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == f"{i}{j}"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert material.material_name == f"{i}{j}{k}"
                material.cas_list.sort(key=lambda x: x.id)
                for m, cas in enumerate(material.cas_list):
                    assert cas.cas_number == f"{i}{j}{k}{m}"

        assert len(product.sds_section8_jsoh_list) == 3
        for j, section8 in enumerate(product.sds_section8_jsoh_list):
            assert section8.category_concentration_id == 200 + j
            assert section8.category_dust_id == 200 + j
            assert section8.category_dust_respirable_id == 200 + j
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == f"{i}{j}"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert material.material_name == f"{i}{j}{k}"
                material.cas_list.sort(key=lambda x: x.id)
                for m, cas in enumerate(material.cas_list):
                    assert cas.cas_number == f"{i}{j}{k}{m}"

        assert len(product.sds_section9_list) == 3
        product.sds_section9_list.sort(key=lambda x: x.condition)
        for j, section9 in enumerate(product.sds_section9_list):
            assert section9.condition == f"{i}{j}"
            assert section9.flash_point == f"{i}{j}"
            assert section9.physical_condition == f"{i}{j}"
            assert section9.form == f"{i}{j}"
            assert section9.measurement_method == f"{i}{j}"

        assert len(product.sds_section9_flash_point_list) == 3
        product.sds_section9_flash_point_list.sort(key=lambda x: x.flash_point)
        for j, flash_point in enumerate(product.sds_section9_flash_point_list):
            assert flash_point.flash_point == f"{i}{j}"
            assert flash_point.unit_id == 100
            assert flash_point.flash_point_min == j
            assert flash_point.flash_point_max == j
            assert flash_point.flash_point_inequality_sign == j
            assert flash_point.measurement_method == f"{i}{j}"

        assert len(product.sds_section9_boiling_point_list) == 3
        product.sds_section9_boiling_point_list.sort(
            key=lambda x: x.boiling_point)
        for j, boiling_point in enumerate(product.sds_section9_boiling_point_list):
            assert boiling_point.boiling_point == f"{i}{j}"
            assert boiling_point.unit_id == 100
            assert boiling_point.boiling_point_min == j
            assert boiling_point.boiling_point_max == j
            assert boiling_point.boiling_point_inequality_sign == j
            assert boiling_point.measurement_method == f"{i}{j}"

        assert len(product.sds_section15_list) == 3
        product.sds_section15_list.sort(key=lambda x: x.id)
        for j, section15 in enumerate(product.sds_section15_list):
            assert section15.law_id == 100000000
            assert section15.regulation1_id == 200000000
            assert section15.regulation2_id == 200000000
            assert section15.regulation3_id == 200000000
            assert section15.regulation4_id == 200000000
            assert section15.regulation5_id == 200000000
            assert section15.applicable is True
            assert section15.text == "AI入力"
            section15.material_list.sort(key=lambda x: x.id)
            for k, material in enumerate(section15.material_list):
                assert material.material_name == f"{i}{j}{k}"
                material.cas_list.sort(key=lambda x: x.id)
                for m, cas in enumerate(material.cas_list):
                    assert cas.cas_number == f"{i}{j}{k}{m}"


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["status_id", "expected_status"],
    [
      pytest.param(StatusId.UPLOADING, status.HTTP_200_OK, id="success"),
      pytest.param(StatusId.ASSORT, status.HTTP_200_OK, id="success"),
      pytest.param(StatusId.ASSORT_DONE, status.HTTP_200_OK, id="success"),
      pytest.param(StatusId.FIRST_CHECK_PROCESSING, status.HTTP_200_OK, id="success"),
      pytest.param(StatusId.FIRST_CHECK_DONE, status.HTTP_200_OK, id="success"),
      pytest.param(StatusId.SECOND_CHECK_PROCESSING, status.HTTP_200_OK, id="success"),
      pytest.param(StatusId.SECOND_CHECK_DONE, status.HTTP_200_OK, id="success"),
      pytest.param(StatusId.COMPLETED, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(StatusId.PROCESSED, status.HTTP_400_BAD_REQUEST, id="fail"),
    ],
)
def test_update_sds_by_status_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing_nodata,
    db: Session,
    teardown,
    status_id,
    expected_status,
    mocker,
) -> None:
    crud.sds.update_sds_status_id(
        db=db,
        obj_in=schemas.sds.SdsUpdateStatusId(
            status_id=status_id,
        ),
        sds_id=create_sds_first_check_processing_nodata.uuid,
    )
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
            ],
            None,
            None,
        ),
    )

    data = {
        "note": "test",
        "admin_note": "ダブルチェック時のコメント",
        "status_id": create_sds_first_check_processing_nodata.status_id,
        "published_at": datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": create_sds_first_check_processing_nodata.sds_section14.id,
            "sds_id": create_sds_first_check_processing_nodata.uuid,
            "un_number": "1294|1295",
        },
        "updated_by": admin_uuid,
        "sds_section8_list": [
            {
                "id": 0,
                "sds_id": create_sds_first_check_processing_nodata.uuid,
                "skin_protection": "0",
                "deleted_at": None,
            },
            {
                "id": 0,
                "sds_id": create_sds_first_check_processing_nodata.uuid,
                "skin_protection": "1",
                "deleted_at": None,
            },
        ],
        "products": [
            {
                "id": 0,
                "sds_id": create_sds_first_check_processing_nodata.uuid,
                "name": f"{i}",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "name": f"{i}{j}",
                        "phone": f"{i}{j}",
                        "address": f"{i}{j}",
                        "email": f"{i}{j}",
                        "deleted_at": None,
                    }
                    for j in range(3)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "name": f"{i}{j}",
                        "phone": f"{i}{j}",
                        "address": f"{i}{j}",
                        "email": f"{i}{j}",
                        "deleted_at": None,
                    }
                    for j in range(3)
                ],
                "sds_section2_label": {
                    "id": 0,
                    "sds_id": create_sds_first_check_processing_nodata.uuid,
                    "sds_product_id": 0,
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                    "deleted_at": None,
                },
                "sds_section2_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "deleted_at": None,
                        "item_id": j,
                        "category_id": 9999999,
                        "sds_section2_hazard_list": [
                            {
                                "id": 0,
                                "sds_id": create_sds_first_check_processing_nodata.uuid,
                                "sds_section2_id": 0,
                                "hazard_id": 2000000 + j + k,
                            }
                            for k in range(5) if j in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    }
                    for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                "sds_section3": {
                    "id": 0,
                    "sds_id": create_sds_first_check_processing_nodata.uuid,
                    "sds_product_id": 0,
                    "composition_id": 100,
                    "material_list": [
                        {
                            "id": 0,
                            "sds_id": create_sds_first_check_processing_nodata.uuid,
                            "sds_section3_id": 0,
                            "material_name": f"{i}{j}",
                            "concentration": f"{i}{j}",
                            "concentration_inequality_sign": 9,
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "encs_number": f"{i}{j}",
                            "ishl_number": f"{i}{j}",
                            "is_stated": True,
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": 0,
                                    "sds_id": create_sds_first_check_processing_nodata.uuid,
                                    "sds_section3_material_id": 0,
                                    "cas_number": f"{i}{j}{k}",
                                    "deleted_at": None,
                                }
                                for k in range(3)
                            ],
                        }
                        for j in range(3)
                    ],
                },
                "sds_section8_acgih_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "category_id": 200 + j,
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": f"{i}{j}",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": 0,
                                "sds_id": create_sds_first_check_processing_nodata.uuid,
                                "sds_section8_acgih_id": 0,
                                "material_name": f"{i}{j}{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": 0,
                                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                                        "sds_section8_acgih_material_id": 0,
                                        "cas_number": f"{i}{j}{k}{m}",
                                        "deleted_at": None,
                                    }
                                    for m in range(3)
                                ],
                            }
                            for k in range(3)
                        ],
                    }
                    for j in range(3)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "category_user_id": 200 + j,
                        "category_term_id": 200 + j,
                        "category_dust_route_id": 200 + j,
                        "category_measurement_id": 200 + j,
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": f"{i}{j}",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": 0,
                                "sds_id": create_sds_first_check_processing_nodata.uuid,
                                "sds_section8_dnel_dmel_id": 0,
                                "material_name": f"{i}{j}{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": 0,
                                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                                        "sds_section8_dnel_dmel_material_id": 0,
                                        "cas_number": f"{i}{j}{k}{m}",
                                        "deleted_at": None,
                                    }
                                    for m in range(3)
                                ],
                            }
                            for k in range(3)
                        ],
                    }
                    for j in range(3)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "category_concentration_id": 200 + j,
                        "category_dust_id": 200 + j,
                        "category_dust_respirable_id": 200 + j,
                        "concentration": j,
                        "concentration_note": f"{i}{j}",
                        "concentration_unit": f"{i}{j}",
                        "amount": j,
                        "amount_note": f"{i}{j}",
                        "amount_unit": f"{i}{j}",
                        "other": f"{i}{j}",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": 0,
                                "sds_id": create_sds_first_check_processing_nodata.uuid,
                                "sds_section8_jsoh_id": 0,
                                "material_name": f"{i}{j}{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": 0,
                                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                                        "sds_section8_jsoh_material_id": 0,
                                        "cas_number": f"{i}{j}{k}{m}",
                                        "deleted_at": None,
                                    }
                                    for m in range(3)
                                ],
                            }
                            for k in range(3)
                        ],
                    }
                    for j in range(3)
                ],
                "sds_section9_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "condition": f"{i}{j}",
                        "flash_point": f"{i}{j}",
                        "physical_condition": f"{i}{j}",
                        "form": f"{i}{j}",
                        "measurement_method": f"{i}{j}",
                        "deleted_at": None,
                    }
                    for j in range(3)
                ],
                "sds_section9_flash_point_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "flash_point": f"{i}{j}",
                        "unit_id": 100,
                        "flash_point_min": j,
                        "flash_point_max": j,
                        "flash_point_inequality_sign": j,
                        "measurement_method": f"{i}{j}",
                    }
                    for j in range(3)
                ],
                "sds_section9_boiling_point_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "boiling_point": f"{i}{j}",
                        "unit_id": 100,
                        "boiling_point_min": j,
                        "boiling_point_max": j,
                        "boiling_point_inequality_sign": j,
                        "measurement_method": f"{i}{j}",
                    }
                    for j in range(3)
                ],
                "sds_section15_list": [
                    {
                        "id": 0,
                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                        "sds_product_id": 0,
                        "law_id": 100000000,
                        "regulation1_id": 200000000,
                        "regulation2_id": 200000000,
                        "regulation3_id": 200000000,
                        "regulation4_id": 200000000,
                        "regulation5_id": 200000000,
                        "applicable": True,
                        "text": "AI入力",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": 0,
                                "sds_id": create_sds_first_check_processing_nodata.uuid,
                                "sds_section15_id": 0,
                                "material_name": f"{i}{j}{k}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": 0,
                                        "sds_id": create_sds_first_check_processing_nodata.uuid,
                                        "sds_section15_material_id": 0,
                                        "cas_number": f"{i}{j}{k}{m}",
                                        "deleted_at": None,
                                    }
                                    for m in range(3)
                                ],
                            }
                            for k in range(3)
                        ],
                    }
                    for j in range(3)
                ],
            }
            for i in range(3)
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_first_check_processing_nodata.uuid}",  # noqa
        json=data,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status

    if expected_status != status.HTTP_200_OK:
        return

    sds: Optional[models.Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_first_check_processing_nodata.uuid,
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
        raise ValueError("sds is None")

    assert sds.id == create_sds_first_check_processing_nodata.id
    assert sds.uuid == create_sds_first_check_processing_nodata.uuid
    assert sds.replaced_name == create_sds_first_check_processing_nodata.replaced_name
    assert sds.timestamp == create_sds_first_check_processing_nodata.timestamp
    assert sds.company_id == create_sds_first_check_processing_nodata.company_id
    assert sds.updated_by == admin_uuid
    assert sds.published_at.strftime("%Y-%m-%d") == datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.revised_at.strftime("%Y-%m-%d") == datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.note == data["note"]
    assert sds.admin_note == data["admin_note"]
    assert sds.deleted_at is None

    assert sds.status_id == create_sds_first_check_processing_nodata.status_id

    assert len(sds.sds_section8_list) == 2
    sds.sds_section8_list.sort(key=lambda x: x.id)
    for i, section8 in enumerate(sds.sds_section8_list):
        assert section8.skin_protection == f"{i}"

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == f"{i}"

        assert len(product.sds_section1_importers) == 3
        product.sds_section1_importers.sort(key=lambda x: x.name)
        for j, importer in enumerate(product.sds_section1_importers):
            assert importer.name == f"{i}{j}"
            assert importer.address == f"{i}{j}"
            assert importer.phone == f"{i}{j}"
            assert importer.email == f"{i}{j}"

        assert len(product.sds_section1_manufacturers) == 3
        product.sds_section1_manufacturers.sort(key=lambda x: x.name)
        for j, manufacturer in enumerate(product.sds_section1_manufacturers):
            assert manufacturer.name == f"{i}{j}"
            assert manufacturer.address == f"{i}{j}"
            assert manufacturer.phone == f"{i}{j}"
            assert manufacturer.email == f"{i}{j}"

        product.sds_section2_list.sort(key=lambda x: x.item_id)
        for j, section2 in enumerate(product.sds_section2_list):
            assert section2.item_id == Section2GHSItemId.EXPLOSIVES + 1000 * j
            assert section2.category_id == Section2GHSCategoryId.NOT_CATEGORIZABLE
            section2.sds_section2_hazard_list.sort(key=lambda x: x.hazard_id)
            if section2.item_id in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]:
                assert len(section2.sds_section2_hazard_list) == 5
                for k, hazard in enumerate(section2.sds_section2_hazard_list):
                    assert hazard.hazard_id == 2000000 + section2.item_id + k
            else:
                assert len(section2.sds_section2_hazard_list) == 0

        assert len(product.sds_section3.material_list) == 3
        product.sds_section3.material_list.sort(key=lambda x: x.material_name)
        for j, material in enumerate(product.sds_section3.material_list):
            assert material.material_name == f"{i}{j}"
            assert material.concentration == f"{i}{j}"
            assert material.encs_number == f"{i}{j}"
            assert material.ishl_number == f"{i}{j}"
            assert material.concentration_inequality_sign == 9
            assert material.concentration_unit == "%"
            assert material.concentration_min == 9.5
            assert material.concentration_max == 80.5

            assert len(material.cas_list) == 3
            material.cas_list.sort(key=lambda x: x.cas_number)
            for k, cas in enumerate(material.cas_list):
                assert cas.cas_number == f"{i}{j}{k}"

        assert len(product.sds_section8_acgih_list) == 3
        for j, section8 in enumerate(product.sds_section8_acgih_list):
            assert section8.category_id == 200 + j
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == f"{i}{j}"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert material.material_name == f"{i}{j}{k}"
                material.cas_list.sort(key=lambda x: x.id)
                for m, cas in enumerate(material.cas_list):
                    assert cas.cas_number == f"{i}{j}{k}{m}"

        assert len(product.sds_section8_dnel_dmel_list) == 3
        for j, section8 in enumerate(product.sds_section8_dnel_dmel_list):
            assert section8.category_user_id == 200 + j
            assert section8.category_term_id == 200 + j
            assert section8.category_dust_route_id == 200 + j
            assert section8.category_measurement_id == 200 + j
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == f"{i}{j}"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert material.material_name == f"{i}{j}{k}"
                material.cas_list.sort(key=lambda x: x.id)
                for m, cas in enumerate(material.cas_list):
                    assert cas.cas_number == f"{i}{j}{k}{m}"

        assert len(product.sds_section8_jsoh_list) == 3
        for j, section8 in enumerate(product.sds_section8_jsoh_list):
            assert section8.category_concentration_id == 200 + j
            assert section8.category_dust_id == 200 + j
            assert section8.category_dust_respirable_id == 200 + j
            assert section8.concentration == j
            assert section8.concentration_note == f"{i}{j}"
            assert section8.concentration_unit == f"{i}{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{i}{j}"
            assert section8.amount_unit == f"{i}{j}"
            assert section8.other == f"{i}{j}"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert material.material_name == f"{i}{j}{k}"
                material.cas_list.sort(key=lambda x: x.id)
                for m, cas in enumerate(material.cas_list):
                    assert cas.cas_number == f"{i}{j}{k}{m}"

        assert len(product.sds_section9_list) == 3
        product.sds_section9_list.sort(key=lambda x: x.condition)
        for j, section9 in enumerate(product.sds_section9_list):
            assert section9.condition == f"{i}{j}"
            assert section9.flash_point == f"{i}{j}"
            assert section9.physical_condition == f"{i}{j}"
            assert section9.form == f"{i}{j}"
            assert section9.measurement_method == f"{i}{j}"

        assert len(product.sds_section9_flash_point_list) == 3
        product.sds_section9_flash_point_list.sort(key=lambda x: x.flash_point)
        for j, flash_point in enumerate(product.sds_section9_flash_point_list):
            assert flash_point.flash_point == f"{i}{j}"
            assert flash_point.unit_id == 100
            assert flash_point.flash_point_min == j
            assert flash_point.flash_point_max == j
            assert flash_point.flash_point_inequality_sign == j
            assert flash_point.measurement_method == f"{i}{j}"

        assert len(product.sds_section9_boiling_point_list) == 3
        product.sds_section9_boiling_point_list.sort(
            key=lambda x: x.boiling_point)
        for j, boiling_point in enumerate(product.sds_section9_boiling_point_list):
            assert boiling_point.boiling_point == f"{i}{j}"
            assert boiling_point.unit_id == 100
            assert boiling_point.boiling_point_min == j
            assert boiling_point.boiling_point_max == j
            assert boiling_point.boiling_point_inequality_sign == j
            assert boiling_point.measurement_method == f"{i}{j}"

        assert len(product.sds_section15_list) == 3
        product.sds_section15_list.sort(key=lambda x: x.id)
        for j, section15 in enumerate(product.sds_section15_list):
            assert section15.law_id == 100000000
            assert section15.regulation1_id == 200000000
            assert section15.regulation2_id == 200000000
            assert section15.regulation3_id == 200000000
            assert section15.regulation4_id == 200000000
            assert section15.regulation5_id == 200000000
            assert section15.applicable is True
            assert section15.text == "AI入力"
            section15.material_list.sort(key=lambda x: x.id)
            for k, material in enumerate(section15.material_list):
                assert material.material_name == f"{i}{j}{k}"
                material.cas_list.sort(key=lambda x: x.id)
                for m, cas in enumerate(material.cas_list):
                    assert cas.cas_number == f"{i}{j}{k}{m}"


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_create_assistant_log_by_role_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
) -> None:
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )
    if role_id == RoleId.ADMIN:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
                ],
                None,
                None,
            ),
        )
    elif role_id >= RoleId.ASSISTANT:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
                None,
                None,
            ),
        )
    else:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [],
                None,
                None,
            ),
        )
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status

    if expected_status != status.HTTP_200_OK:
        return

    assistant_logs = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert assistant_logs[0].user_id == admin_uuid
    assert assistant_logs[0].sds_id == create_sds_assort.uuid
    assert assistant_logs[0].started_at == datetime.now()
    assert assistant_logs[0].ended_at is None
    assert assistant_logs[0].deleted_at is None

    sds = crud.sds.get(db=db, uuid=create_sds_assort.uuid)
    if sds is None:
        raise Exception
    assert sds.status_id == StatusId.FIRST_CHECK_PROCESSING
    assert sds.status_id != create_sds_assort.status_id


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="success"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_create_assistant_log_cross_check_by_role_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
) -> None:
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId(role_id).to_okta_group_id()]],
            None,
            None,
        ),
    )
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/assistant/log/crosscheck/start",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status

    if expected_status != status.HTTP_200_OK:
        return

    assistant_logs = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(assistant_logs) == 1
    assert assistant_logs[0].user_id == admin_uuid
    assert assistant_logs[0].sds_id == create_sds_assort.uuid
    assert assistant_logs[0].started_at == datetime.now()
    assert assistant_logs[0].ended_at is None
    assert assistant_logs[0].deleted_at is None

    sds = crud.sds.get_sds(
        db=db,
        uuid=create_sds_assort.uuid,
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
        raise Exception
    assert sds.status_id == StatusId.SECOND_CHECK_PROCESSING
    assert sds.status_id != create_sds_assort.status_id


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "limit", "expected_status", "expected_sds_length"],
    [
      pytest.param(RoleId.ADMIN, 50, status.HTTP_200_OK, 50, id="success"),
      pytest.param(RoleId.SUPERVISOR, 50, status.HTTP_200_OK, 50, id="success"),
      pytest.param(RoleId.MANAGER, 50, status.HTTP_200_OK, 50, id="success"),
      pytest.param(RoleId.ASSISTANT, 50, status.HTTP_200_OK, 15, id="success"),
      pytest.param(RoleId.USER_ADMIN, 50, status.HTTP_403_FORBIDDEN, 0, id="fail"),
      pytest.param(RoleId.USER_EDITOR, 50, status.HTTP_403_FORBIDDEN, 0, id="fail"),
      pytest.param(RoleId.USER_VIEWER, 50, status.HTTP_403_FORBIDDEN, 0, id="fail"),
    ],
)
def test_get_sdses_by_role_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_assort_done,
    db: Session,
    teardown,
    role_id,
    limit,
    expected_status,
    expected_sds_length,
    mocker,
) -> None:
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )
    if role_id == RoleId.ADMIN:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_MANAGER],
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
                ],
                None,
                None,
            ),
        )
    elif role_id >= RoleId.MANAGER:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_MANAGER],
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
                ],
                None,
                None,
            ),
        )
    elif role_id >= RoleId.SUPERVISOR:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
                ],
                None,
                None,
            ),
        )
    elif role_id >= RoleId.ASSISTANT:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
                None,
                None,
            ),
        )
    else:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [],
                None,
                None,
            ),
        )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses?limit={limit}&page=0&status_id_list=20000&has_product=true&has_section1=false&has_section2=false&has_section3=true&has_section8=false&has_section8_acgih=false&has_section8_jsoh=false&has_section8_dnel_dmel=false&has_section9=false&has_section14=false&has_section15=false&has_assistant_log=false&has_assistant_log_cross_check=false&has_assistant_log_cannot_analysis=true&has_user_reanalysis_comment=true&has_sds_type=true",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    response = r.json()

    assert r.status_code == expected_status
    if expected_status != status.HTTP_200_OK:
        return
    
    assert len(response["sdses"]) == expected_sds_length


def test_admin_get_sdses_success_with_page(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_assort_done,
    create_superuser,
    request_as_admin,
    db: Session,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=settings.FIRST_SUPERUSER,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
            ],
            None,
            None,
        ),
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses?limit=15&page=3&status_id_list=20000&has_product=true&has_section1=false&has_section2=false&has_section3=true&has_section8=false&has_section8_acgih=false&has_section8_jsoh=false&has_section8_dnel_dmel=false&has_section9=false&has_section14=false&has_section15=false&has_assistant_log=false&has_assistant_log_cross_check=false&has_assistant_log_cannot_analysis=true&has_user_reanalysis_comment=true&has_sds_type=true",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 5


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_update_sds_status_id_by_role_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
) -> None:
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )
    if role_id == RoleId.ADMIN:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
                    *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
                ],
                None,
                None,
            ),
        )
    elif role_id >= RoleId.ASSISTANT:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
                None,
                None,
            ),
        )
    else:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [],
                None,
                None,
            ),
        )
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_assort.uuid}/status_id",
        json={"status_id": int(StatusId.COMPLETED), },
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    sds = crud.sds.get_sds(db=db, uuid=create_sds_assort.uuid)
    if sds is None:
        raise Exception

    assert r.status_code == expected_status

    if expected_status == status.HTTP_200_OK:
        assert sds.status_id == StatusId.COMPLETED
    else:
        assert sds.status_id == StatusId.ASSORT


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_delete_sdses_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    db: Session,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=settings.FIRST_SUPERUSER,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
            ],
            None,
            None,
        ),
    )
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_assort.uuid]},
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert r.status_code == 200

    sdses = db.query(models.Sds).filter(models.Sds.uuid == create_sds_assort.uuid).all()

    for sds in sdses:
        assert sds.deleted_at == datetime.now()


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_delete_sds_by_role_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
) -> None:
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )
    if role_id == RoleId.ADMIN:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],],
                None,
                None,
            ),
        )
    elif role_id >= RoleId.ASSISTANT:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
                None,
                None,
            ),
        )
    else:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [],
                None,
                None,
            ),
        )
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_assort.uuid]},
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status

    sdses = db.query(models.Sds).filter(models.Sds.uuid == create_sds_assort.uuid).all()

    for sds in sdses:
        if expected_status == status.HTTP_200_OK:
            assert sds.deleted_at == datetime.now()
        else:
            assert sds.deleted_at is None


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.MANAGER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_update_sds_by_ai_by_role(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing_nodata,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
) -> None:
    mocker.patch(
        "google.cloud.pubsub_v1.PublisherClient.publish",
        return_value=dict(id=""),
    )
    mocker.patch(
        "google.cloud.pubsub_v1.PublisherClient.topic_path",
        return_value=dict(id=""),
    )
    mocker.patch(
        "google.oauth2.service_account.Credentials.from_service_account_info",
        return_value=dict(id=""),
    )
    crud.sds.update_sds_status_id(
        db=db,
        obj_in=schemas.sds.SdsUpdateStatusId(
            status_id=StatusId.ASSORT_DONE,
        ),
        sds_id=create_sds_first_check_processing_nodata.uuid,
    )
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )
    if role_id == RoleId.ADMIN:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],],
                None,
                None,
            ),
        )
    elif role_id >= RoleId.ASSISTANT:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
                None,
                None,
            ),
        )
    else:
        mocker.patch(
            "okta.client.Client.list_user_groups",
            return_value=(
                [],
                None,
                None,
            ),
        )
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_first_check_processing_nodata.uuid}/analysis",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["status_id", "expected_status"],
    [
      pytest.param(StatusId.UPLOADING, status.HTTP_200_OK, id="success"),
      pytest.param(StatusId.ASSORT, status.HTTP_200_OK, id="success"),
      pytest.param(StatusId.ASSORT_DONE, status.HTTP_200_OK, id="success"),
      pytest.param(StatusId.FIRST_CHECK_PROCESSING, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(StatusId.FIRST_CHECK_DONE, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(StatusId.SECOND_CHECK_PROCESSING, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(StatusId.SECOND_CHECK_DONE, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(StatusId.COMPLETED, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(StatusId.PROCESSED, status.HTTP_400_BAD_REQUEST, id="fail"),
    ],
)
def test_update_sds_by_ai_by_status(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing_nodata,
    db: Session,
    teardown,
    status_id,
    expected_status,
    mocker,
) -> None:
    mocker.patch(
        "google.cloud.pubsub_v1.PublisherClient.publish",
        return_value=dict(id=""),
    )
    mocker.patch(
        "google.cloud.pubsub_v1.PublisherClient.topic_path",
        return_value=dict(id=""),
    )
    mocker.patch(
        "google.oauth2.service_account.Credentials.from_service_account_info",
        return_value=dict(id=""),
    )
    crud.sds.update_sds_status_id(
        db=db,
        obj_in=schemas.sds.SdsUpdateStatusId(
            status_id=status_id,
        ),
        sds_id=create_sds_first_check_processing_nodata.uuid,
    )
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )

    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
            ],
            None,
            None,
        ),
    )
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_first_check_processing_nodata.uuid}/analysis",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status
