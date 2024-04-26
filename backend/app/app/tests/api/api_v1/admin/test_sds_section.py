import datetime
from typing import Optional

import pytest
from app import crud
from app.constant.enum import Section2GHSItemId, Section2GHSCategoryId
from app.core.config import settings
from app.models import Sds
from app.tests.constant.sds import (
    request_sds_product_body_from_ai,
    request_sds_section0_from_ai,
)

from fastapi.testclient import TestClient


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section0(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort,
    create_admin_company,
    create_supervisor_user,
    create_bot_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort.uuid}/section0",  # noqa
        headers=botuser_token_headers,
        json=request_sds_section0_from_ai,
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort.uuid,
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

    assert r.status_code == 200
    assert sds.published_at == datetime.date(2021, 1, 1)
    assert sds.revised_at == datetime.date(2021, 1, 1)
    assert len(sds.sds_section8_list) == 1

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is True
    assert prev_section_update.is_updated_product is False
    assert prev_section_update.is_updated_section1 is False
    assert prev_section_update.is_updated_section2_ghs is False
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is False
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is False
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section0_without_published_at(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort,
    create_admin_company,
    create_supervisor_user,
    create_bot_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort.uuid}/section0",  # noqa
        headers=botuser_token_headers,
        json={**request_sds_section0_from_ai, "published_at": None},
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort.uuid,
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

    assert r.status_code == 200
    assert sds.published_at is None
    assert sds.revised_at == datetime.date(2021, 1, 1)
    assert len(sds.sds_section8_list) == 1

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is True
    assert prev_section_update.is_updated_product is False
    assert prev_section_update.is_updated_section1 is False
    assert prev_section_update.is_updated_section2_ghs is False
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is False
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is False
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section0_without_revised_at(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort,
    create_admin_company,
    create_supervisor_user,
    create_bot_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort.uuid}/section0",  # noqa
        headers=botuser_token_headers,
        json={**request_sds_section0_from_ai, "revised_at": None},
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort.uuid,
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

    assert r.status_code == 200
    assert sds.published_at == datetime.date(2021, 1, 1)
    assert sds.revised_at is None
    assert len(sds.sds_section8_list) == 1

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is True
    assert prev_section_update.is_updated_product is False
    assert prev_section_update.is_updated_section1 is False
    assert prev_section_update.is_updated_section2_ghs is False
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is False
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is False
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_products(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort,
    create_admin_company,
    create_supervisor_user,
    create_bot_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort.uuid}/product",  # noqa
        headers=botuser_token_headers,
        json=[
            request_sds_product_body_from_ai,
            request_sds_product_body_from_ai,
            request_sds_product_body_from_ai,
        ],
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort.uuid,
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

    assert r.status_code == 200

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == "0"

        product.sds_section2_list.sort(key=lambda x: x.item_id)
        for j, section2 in enumerate(product.sds_section2_list):
            assert section2.item_id == Section2GHSItemId.EXPLOSIVES + 1000 * j
            assert section2.category_id == Section2GHSCategoryId.DEFAULT
            assert len(section2.sds_section2_hazard_list) == 0

        assert len(product.sds_section1_importers) == 0
        assert len(product.sds_section1_manufacturers) == 0
        assert len(product.sds_section3.material_list) == 0
        assert len(product.sds_section8_acgih_list) == 0
        assert len(product.sds_section8_dnel_dmel_list) == 0
        assert len(product.sds_section8_jsoh_list) == 0
        assert len(product.sds_section9_list) == 0
        assert len(product.sds_section9_flash_point_list) == 0
        assert len(product.sds_section9_boiling_point_list) == 0
        assert len(product.sds_section15_list) == 0

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is False
    assert prev_section_update.is_updated_product is True
    assert prev_section_update.is_updated_section1 is False
    assert prev_section_update.is_updated_section2_ghs is False
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is False
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is False
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section1(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort_with_product,
    create_admin_company,
    create_supervisor_user,
    create_bot_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort_with_product.uuid}/product/section1",  # noqa
        headers=botuser_token_headers,
        json={
            "sds_section1_importers": [
                {
                    "id": 0,
                    "sds_id": create_sds_before_assort_with_product.uuid,
                    "sds_product_id": 0,
                    "name": f"{str(i)}",
                    "phone": f"{str(i)}",
                    "address": f"{str(i)}",
                    "email": f"{str(i)}",
                    "deleted_at": None,
                }
                for i in range(3)
            ],
            "sds_section1_manufacturers": [
                {
                    "id": 0,
                    "sds_id": create_sds_before_assort_with_product.uuid,
                    "sds_product_id": 0,
                    "name": f"{str(i)}",
                    "phone": f"{str(i)}",
                    "address": f"{str(i)}",
                    "email": f"{str(i)}",
                    "deleted_at": None,
                }
                for i in range(3)
            ],
        },
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort_with_product.uuid,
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

    assert r.status_code == 200

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == f"{i}"

        for j, section2 in enumerate(product.sds_section2_list):
            assert section2.item_id == Section2GHSItemId.EXPLOSIVES + 1000 * j
            assert section2.category_id == Section2GHSCategoryId.DEFAULT
            assert len(section2.sds_section2_hazard_list) == 0

        assert len(product.sds_section1_importers) == 3
        assert len(product.sds_section1_manufacturers) == 3
        assert len(product.sds_section3.material_list) == 0
        assert len(product.sds_section8_acgih_list) == 0
        assert len(product.sds_section8_dnel_dmel_list) == 0
        assert len(product.sds_section8_jsoh_list) == 0
        assert len(product.sds_section9_list) == 0
        assert len(product.sds_section9_flash_point_list) == 0
        assert len(product.sds_section9_boiling_point_list) == 0
        assert len(product.sds_section15_list) == 0

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort_with_product.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is False
    assert prev_section_update.is_updated_product is False
    assert prev_section_update.is_updated_section1 is True
    assert prev_section_update.is_updated_section2_ghs is False
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is False
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is False
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section1_only_importers(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort_with_product,
    create_admin_company,
    create_supervisor_user,
    create_bot_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort_with_product.uuid}/product/section1",  # noqa
        headers=botuser_token_headers,
        json={
            "sds_section1_importers": [
                {
                    "id": 0,
                    "sds_id": create_sds_before_assort_with_product.uuid,
                    "sds_product_id": 0,
                    "name": f"{str(i)}",
                    "phone": f"{str(i)}",
                    "address": f"{str(i)}",
                    "email": f"{str(i)}",
                    "deleted_at": None,
                }
                for i in range(3)
            ],
            "sds_section1_manufacturers": [],
        },
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort_with_product.uuid,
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

    assert r.status_code == 200

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == f"{i}"

        product.sds_section2_list.sort(key=lambda x: x.item_id)
        for j, section2 in enumerate(product.sds_section2_list):
            assert section2.item_id == Section2GHSItemId.EXPLOSIVES + 1000 * j
            assert section2.category_id == Section2GHSCategoryId.DEFAULT
            assert len(section2.sds_section2_hazard_list) == 0

        assert len(product.sds_section1_importers) == 3
        assert len(product.sds_section1_manufacturers) == 0
        assert len(product.sds_section3.material_list) == 0
        assert len(product.sds_section8_acgih_list) == 0
        assert len(product.sds_section8_dnel_dmel_list) == 0
        assert len(product.sds_section8_jsoh_list) == 0
        assert len(product.sds_section9_list) == 0
        assert len(product.sds_section9_flash_point_list) == 0
        assert len(product.sds_section9_boiling_point_list) == 0
        assert len(product.sds_section15_list) == 0

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort_with_product.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is False
    assert prev_section_update.is_updated_product is False
    assert prev_section_update.is_updated_section1 is True
    assert prev_section_update.is_updated_section2_ghs is False
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is False
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is False
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section1_only_manufacturers(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort_with_product,
    create_admin_company,
    create_supervisor_user,
    create_bot_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort_with_product.uuid}/product/section1",  # noqa
        headers=botuser_token_headers,
        json={
            "sds_section1_importers": [],
            "sds_section1_manufacturers": [
                {
                    "id": 0,
                    "sds_id": create_sds_before_assort_with_product.uuid,
                    "sds_product_id": 0,
                    "name": f"{str(i)}",
                    "phone": f"{str(i)}",
                    "address": f"{str(i)}",
                    "email": f"{str(i)}",
                    "deleted_at": None,
                }
                for i in range(3)
            ],
        },
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort_with_product.uuid,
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

    assert r.status_code == 200

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == f"{i}"

        product.sds_section2_list.sort(key=lambda x: x.item_id)
        for j, section2 in enumerate(product.sds_section2_list):
            assert section2.item_id == Section2GHSItemId.EXPLOSIVES + 1000 * j
            assert section2.category_id == Section2GHSCategoryId.DEFAULT
            assert len(section2.sds_section2_hazard_list) == 0

        assert len(product.sds_section1_importers) == 0
        assert len(product.sds_section1_manufacturers) == 3
        assert len(product.sds_section3.material_list) == 0
        assert len(product.sds_section8_acgih_list) == 0
        assert len(product.sds_section8_dnel_dmel_list) == 0
        assert len(product.sds_section8_jsoh_list) == 0
        assert len(product.sds_section9_list) == 0
        assert len(product.sds_section9_flash_point_list) == 0
        assert len(product.sds_section9_boiling_point_list) == 0
        assert len(product.sds_section15_list) == 0

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort_with_product.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is False
    assert prev_section_update.is_updated_product is False
    assert prev_section_update.is_updated_section1 is True
    assert prev_section_update.is_updated_section2_ghs is False
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is False
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is False
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section1_zero_data(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort_with_product,
    create_admin_company,
    create_supervisor_user,
    create_bot_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort_with_product.uuid}/product/section1",  # noqa
        headers=botuser_token_headers,
        json={
            "sds_section1_importers": [],
            "sds_section1_manufacturers": [],
        },
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort_with_product.uuid,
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

    assert r.status_code == 200

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == f"{i}"

        product.sds_section2_list.sort(key=lambda x: x.item_id)
        for j, section2 in enumerate(product.sds_section2_list):
            assert section2.item_id == Section2GHSItemId.EXPLOSIVES + 1000 * j
            assert section2.category_id == Section2GHSCategoryId.DEFAULT
            assert len(section2.sds_section2_hazard_list) == 0

        assert len(product.sds_section1_importers) == 0
        assert len(product.sds_section1_manufacturers) == 0
        assert len(product.sds_section3.material_list) == 0
        assert len(product.sds_section8_acgih_list) == 0
        assert len(product.sds_section8_dnel_dmel_list) == 0
        assert len(product.sds_section8_jsoh_list) == 0
        assert len(product.sds_section9_list) == 0
        assert len(product.sds_section9_flash_point_list) == 0
        assert len(product.sds_section9_boiling_point_list) == 0
        assert len(product.sds_section15_list) == 0

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort_with_product.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is False
    assert prev_section_update.is_updated_product is False
    assert prev_section_update.is_updated_section1 is True
    assert prev_section_update.is_updated_section2_ghs is False
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is False
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is False
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section3(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort_with_product,
    create_admin_company,
    create_bot_user,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort_with_product.uuid}/product/section3",  # noqa
        headers=botuser_token_headers,
        json={
            "id": 0,
            "sds_id": create_sds_before_assort_with_product.uuid,
            "sds_product_id": 0,
            "composition_id": 0,
            "deleted_at": None,
            "material_list": [
                {
                    "id": 0,
                    "sds_id": create_sds_before_assort_with_product.uuid,
                    "sds_section3_id": 0,
                    "material_name": f"{str(j)}",
                    "concentration": f"{str(j)}",
                    "encs_number": f"{str(j)}",
                    "ishl_number": f"{str(j)}",
                    "is_statement": "true",
                    "concentration_inequality_sign": 1,
                    "concentration_unit": "%",
                    "concentration_min": j,
                    "concentration_max": j,
                    "cas_list": [
                        {
                            "id": 0,
                            "sds_id": create_sds_before_assort_with_product.uuid,  # noqa
                            "sds_section3_material_id": 0,
                            "cas_number": f"{str(k)}",
                            "deleted_at": None,
                        }
                        for k in range(3)
                    ],
                }
                for j in range(3)
            ],
        },
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort_with_product.uuid,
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

    assert r.status_code == 200

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.sds_section3.composition_id == 0
        assert len(product.sds_section3.material_list) == 3
        product.sds_section3.material_list.sort(key=lambda x: x.material_name)
        for j, material in enumerate(product.sds_section3.material_list):
            assert material.material_name == f"{j}"
            assert material.concentration == f"{j}"
            assert material.encs_number == f"{j}"
            assert material.ishl_number == f"{j}"
            assert material.is_statement == True
            assert material.concentration_inequality_sign == 1
            assert material.concentration_unit == "%"
            assert material.concentration_min == j
            assert material.concentration_max == j
            assert len(material.cas_list) == 3
            material.cas_list.sort(key=lambda x: x.cas_number)
            for k, cas in enumerate(material.cas_list):
                assert cas.cas_number == f"{k}"

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort_with_product.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is False
    assert prev_section_update.is_updated_product is False
    assert prev_section_update.is_updated_section1 is False
    assert prev_section_update.is_updated_section2_ghs is False
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is True
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is False
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section3_fail_with_manager(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort_with_product,
    create_admin_company,
    create_supervisor_user,
    create_manager_user,
    manager_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort_with_product.uuid}/product/section3",  # noqa
        headers=manager_user_token_headers,
        json={
            "id": 0,
            "sds_id": create_sds_before_assort_with_product.uuid,
            "sds_product_id": 0,
            "composition_id": 0,
            "deleted_at": None,
            "material_list": [
                {
                    "id": 0,
                    "sds_id": create_sds_before_assort_with_product.uuid,
                    "sds_section3_id": 0,
                    "material_name": f"{str(j)}",
                    "concentration": f"{str(j)}",
                    "encs_number": f"{str(j)}",
                    "ishl_number": f"{str(j)}",
                    "is_statement": "true",
                    "concentration_inequality_sign": 1,
                    "concentration_unit": "%",
                    "concentration_min": j,
                    "concentration_max": j,
                    "cas_list": [
                        {
                            "id": 0,
                            "sds_id": create_sds_before_assort_with_product.uuid,  # noqa
                            "sds_section3_material_id": 0,
                            "cas_number": f"{str(k)}",
                            "deleted_at": None,
                        }
                        for k in range(3)
                    ],
                }
                for j in range(3)
            ],
        },
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section3_fail_with_supervisor(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort_with_product,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort_with_product.uuid}/product/section3",  # noqa
        headers=supervisor_user_token_headers,
        json={
            "id": 0,
            "sds_id": create_sds_before_assort_with_product.uuid,
            "sds_product_id": 0,
            "composition_id": 0,
            "deleted_at": None,
            "material_list": [
                {
                    "id": 0,
                    "sds_id": create_sds_before_assort_with_product.uuid,
                    "sds_section3_id": 0,
                    "material_name": f"{str(j)}",
                    "concentration": f"{str(j)}",
                    "encs_number": f"{str(j)}",
                    "ishl_number": f"{str(j)}",
                    "is_statement": "true",
                    "concentration_inequality_sign": 1,
                    "concentration_unit": "%",
                    "concentration_min": j,
                    "concentration_max": j,
                    "cas_list": [
                        {
                            "id": 0,
                            "sds_id": create_sds_before_assort_with_product.uuid,  # noqa
                            "sds_section3_material_id": 0,
                            "cas_number": f"{str(k)}",
                            "deleted_at": None,
                        }
                        for k in range(3)
                    ],
                }
                for j in range(3)
            ],
        },
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section3_fail_with_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort_with_product,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort_with_product.uuid}/product/section3",  # noqa
        headers=assistant_user_token_headers,
        json={
            "id": 0,
            "sds_id": create_sds_before_assort_with_product.uuid,
            "sds_product_id": 0,
            "composition_id": 0,
            "deleted_at": None,
            "material_list": [
                {
                    "id": 0,
                    "sds_id": create_sds_before_assort_with_product.uuid,
                    "sds_section3_id": 0,
                    "material_name": f"{str(j)}",
                    "concentration": f"{str(j)}",
                    "encs_number": f"{str(j)}",
                    "ishl_number": f"{str(j)}",
                    "is_statement": "true",
                    "concentration_inequality_sign": 1,
                    "concentration_unit": "%",
                    "concentration_min": j,
                    "concentration_max": j,
                    "cas_list": [
                        {
                            "id": 0,
                            "sds_id": create_sds_before_assort_with_product.uuid,  # noqa
                            "sds_section3_material_id": 0,
                            "cas_number": f"{str(k)}",
                            "deleted_at": None,
                        }
                        for k in range(3)
                    ],
                }
                for j in range(3)
            ],
        },
    )
    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section9(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort_with_product,
    create_admin_company,
    create_supervisor_user,
    create_bot_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort_with_product.uuid}/product/section9",  # noqa
        headers=botuser_token_headers,
        json={
            "sds_section9_list": [
                {
                    "id": 0,
                    "sds_id": create_sds_before_assort_with_product.uuid,
                    "sds_product_id": 0,
                    "condition": f"{str(i)}",
                    "flash_point": f"{str(i)}",
                    "physical_condition": f"{str(i)}",
                    "form": f"{str(i)}",
                    "measurement_method": f"{str(i)}",
                    "deleted_at": None,
                }
                for i in range(3)
            ],
            "sds_section9_flash_point_list": [
                {
                    "id": 0,
                    "sds_id": create_sds_before_assort_with_product.uuid,
                    "sds_product_id": 0,
                    "flash_point": f"{str(i)}",
                    "unit_id": 100,
                    "flash_point_min": i,
                    "flash_point_max": i,
                    "flash_point_inequality_sign": i,
                    "measurement_method": f"{str(i)}",
                    "deleted_at": None,
                }
                for i in range(3)
            ],
            "sds_section9_boiling_point_list": [
                {
                    "id": 0,
                    "sds_id": create_sds_before_assort_with_product.uuid,
                    "sds_product_id": 0,
                    "boiling_point": f"{str(i)}",
                    "unit_id": 100,
                    "boiling_point_min": i,
                    "boiling_point_max": i,
                    "boiling_point_inequality_sign": i,
                    "measurement_method": f"{str(i)}",
                    "deleted_at": None,
                }
                for i in range(3)
            ],
        },
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort_with_product.uuid,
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

    assert r.status_code == 200

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert len(product.sds_section1_importers) == 0
        assert len(product.sds_section1_manufacturers) == 0
        assert len(product.sds_section3.material_list) == 0
        assert len(product.sds_section8_acgih_list) == 0
        assert len(product.sds_section8_dnel_dmel_list) == 0
        assert len(product.sds_section8_jsoh_list) == 0
        assert len(product.sds_section9_list) == 3
        assert len(product.sds_section9_flash_point_list) == 3
        assert len(product.sds_section9_boiling_point_list) == 3
        assert len(product.sds_section15_list) == 0

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort_with_product.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is False
    assert prev_section_update.is_updated_product is False
    assert prev_section_update.is_updated_section1 is False
    assert prev_section_update.is_updated_section2_ghs is False
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is False
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is True
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section9_blank(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort_with_product,
    create_admin_company,
    create_supervisor_user,
    create_bot_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort_with_product.uuid}/product/section9",  # noqa
        headers=botuser_token_headers,
        json={
            "sds_section9_list": [],
            "sds_section9_flash_point_list": [],
            "sds_section9_boiling_point_list": [],
        },
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort_with_product.uuid,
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

    assert r.status_code == 200

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert len(product.sds_section1_importers) == 0
        assert len(product.sds_section1_manufacturers) == 0
        assert len(product.sds_section3.material_list) == 0
        assert len(product.sds_section8_acgih_list) == 0
        assert len(product.sds_section8_dnel_dmel_list) == 0
        assert len(product.sds_section8_jsoh_list) == 0
        assert len(product.sds_section9_list) == 0
        assert len(product.sds_section9_flash_point_list) == 0
        assert len(product.sds_section9_boiling_point_list) == 0
        assert len(product.sds_section15_list) == 0

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort_with_product.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is False
    assert prev_section_update.is_updated_product is False
    assert prev_section_update.is_updated_section1 is False
    assert prev_section_update.is_updated_section2_ghs is False
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is False
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is True
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section2_ghs(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort_with_product,
    create_admin_company,
    create_supervisor_user,
    create_bot_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort_with_product.uuid}/product/section2/ghs",  # noqa
        headers=botuser_token_headers,
        json=[
            {
                "id": 0,
                "sds_id": create_sds_before_assort_with_product.uuid,
                "sds_product_id": 0,
                "item_id": item_id,
                "category_id": item_id + 1000000,
                "sds_section2_hazard_list": [],
                "deleted_at": None,
            }
            for item_id in Section2GHSItemId
        ],
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort_with_product.uuid,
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

    assert r.status_code == 200

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == f"{i}"

        product.sds_section2_list.sort(key=lambda x: x.item_id)
        for j, section2 in enumerate(product.sds_section2_list):
            assert section2.category_id == section2.item_id + 1000000
            assert len(section2.sds_section2_hazard_list) == 0

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort_with_product.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is False
    assert prev_section_update.is_updated_product is False
    assert prev_section_update.is_updated_section1 is False
    assert prev_section_update.is_updated_section2_ghs is True
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is False
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is False
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section2_ghs_just_one(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort_with_product,
    create_admin_company,
    create_supervisor_user,
    create_bot_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort_with_product.uuid}/product/section2/ghs",  # noqa
        headers=botuser_token_headers,
        json=[
            {
                "id": 0,
                "sds_id": create_sds_before_assort_with_product.uuid,
                "sds_product_id": 0,
                "item_id": Section2GHSItemId.EXPLOSIVES,
                "category_id": Section2GHSItemId.EXPLOSIVES + 1000000,
                "sds_section2_hazard_list": [],
                "deleted_at": None,
            }
        ],
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort_with_product.uuid,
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

    assert r.status_code == 200

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == f"{i}"

        product.sds_section2_list.sort(key=lambda x: x.item_id)
        for j, section2 in enumerate(product.sds_section2_list):
            if section2.item_id == Section2GHSItemId.EXPLOSIVES:
                assert section2.category_id == section2.item_id + 1000000
            else:
                assert section2.category_id == Section2GHSCategoryId.DEFAULT
            assert len(section2.sds_section2_hazard_list) == 0

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort_with_product.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is False
    assert prev_section_update.is_updated_product is False
    assert prev_section_update.is_updated_section1 is False
    assert prev_section_update.is_updated_section2_ghs is True
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is False
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is False
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_sds_section2_ghs_multiple_item(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_before_assort_with_product,
    create_admin_company,
    create_supervisor_user,
    create_bot_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    create_assistant_log,
    botuser_token_headers,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sdses/{create_sds_before_assort_with_product.uuid}/product/section2/ghs",  # noqa
        headers=botuser_token_headers,
        json=[
            {
                "id": 0,
                "sds_id": create_sds_before_assort_with_product.uuid,
                "sds_product_id": 0,
                "item_id": Section2GHSItemId.EXPLOSIVES,
                "category_id": Section2GHSItemId.EXPLOSIVES + 1000000,
                "sds_section2_hazard_list": [],
                "deleted_at": None,
            },
            {
                "id": 0,
                "sds_id": create_sds_before_assort_with_product.uuid,
                "sds_product_id": 0,
                "item_id": Section2GHSItemId.EXPLOSIVES,
                "category_id": Section2GHSItemId.EXPLOSIVES + 1000001,
                "sds_section2_hazard_list": [],
                "deleted_at": None,
            },
            {
                "id": 0,
                "sds_id": create_sds_before_assort_with_product.uuid,
                "sds_product_id": 0,
                "item_id": Section2GHSItemId.EXPLOSIVES,
                "category_id": Section2GHSItemId.EXPLOSIVES + 1000002,
                "sds_section2_hazard_list": [],
                "deleted_at": None,
            },
        ],
    )
    assert r.status_code == 200

    sds: Optional[Sds] = crud.sds.get_sds(
        db=db,
        uuid=create_sds_before_assort_with_product.uuid,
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

    assert r.status_code == 200

    assert len(sds.sds_products) == 3
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.name == f"{i}"

        product.sds_section2_list.sort(key=lambda x: x.item_id)
        for j, section2 in enumerate(product.sds_section2_list):
            if section2.item_id == Section2GHSItemId.EXPLOSIVES:
                assert section2.category_id in [
                    section2.item_id + 1000000,
                    section2.item_id + 1000001,
                    section2.item_id + 1000002,
                ]
            else:
                assert section2.category_id == Section2GHSCategoryId.DEFAULT
            assert len(section2.sds_section2_hazard_list) == 0

    prev_section_update = crud.sds_section_update_by_ai.get(
        db=db,
        sds_id=create_sds_before_assort_with_product.uuid,
    )
    if prev_section_update is None:
        raise ValueError("prev_section_update is None")
    
    assert prev_section_update.is_updated_section0 is False
    assert prev_section_update.is_updated_product is False
    assert prev_section_update.is_updated_section1 is False
    assert prev_section_update.is_updated_section2_ghs is True
    assert prev_section_update.is_updated_section2_label is False
    assert prev_section_update.is_updated_section3 is False
    assert prev_section_update.is_updated_section8 is False
    assert prev_section_update.is_updated_section8_acgih is False
    assert prev_section_update.is_updated_section8_jsoh is False
    assert prev_section_update.is_updated_section8_dnel_dmel is False
    assert prev_section_update.is_updated_section9 is False
    assert prev_section_update.is_updated_section14 is False
    assert prev_section_update.is_updated_section15 is False
