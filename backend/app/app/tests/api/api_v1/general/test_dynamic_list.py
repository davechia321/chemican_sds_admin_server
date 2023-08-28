import datetime
from typing import Optional

import pytest
from app import crud
from app.core.config import settings
from app.models.assistant_log import AssistantLog
from fastapi.testclient import TestClient


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_dynamic_lists_success_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    normal_user_token_headers,
    create_dynamic_lists,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_lists?company_id={create_admin_company.uuid}&limit=50&page=0",  # noqa
        headers=normal_user_token_headers,
    )
    assert r.status_code == 200
    assert r.json()["total"] == 1
    assert r.json()["items"][0]["id"] == create_dynamic_lists.id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_dynamic_lists_detail_success_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    normal_user_token_headers,
    create_dynamic_lists,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_lists/{create_dynamic_lists.id}",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200
    assert r.json()["name"] == create_dynamic_lists.name
    assert r.json()["description"] == create_dynamic_lists.description
    assert r.json()["created_by"] == create_dynamic_lists.created_by