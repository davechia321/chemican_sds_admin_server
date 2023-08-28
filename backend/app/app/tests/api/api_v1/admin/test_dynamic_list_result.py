import datetime
from typing import Optional

import pytest
from app import crud
from app.core.config import settings
from app.models.assistant_log import AssistantLog
from fastapi.testclient import TestClient


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_post_dynamic_list_results_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_admin_user,
    language_detect_api_token_headers,
    create_dynamic_lists_with_admin_company,
    db,
    teardown,
) -> None:
    data = {
        "dynamic_list_id": create_dynamic_lists_with_admin_company.id,
        "company_id": create_admin_company.uuid,
        "query": "SELECT * FROM sds;"
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_list_results/",  # noqa
        headers=language_detect_api_token_headers,
        json=data,
    )

    assert r.status_code == 200

    db_dynamic_list_result = crud.dynamic_list_result.get_multi_by_dynamic_list_id_and_company_id(db=db, dynamic_list_id=create_dynamic_lists_with_admin_company.id, company_id=create_admin_company.uuid)
    len(db_dynamic_list_result) == 1


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_post_dynamic_list_results_fail_with_superviser_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    create_dynamic_lists_with_admin_company,
    teardown,
) -> None:
    data = {
        "dynamic_list_id": create_dynamic_lists_with_admin_company.id,
        "company_id": create_admin_company.uuid,
        "query": "SELECT * FROM sds;"
    }


    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists",  # noqa
        headers=supervisor_user_token_headers,
        json=data,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_post_dynamic_lists_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    create_dynamic_lists_with_admin_company,
    teardown,
) -> None:
    data = {
        "dynamic_list_id": create_dynamic_lists_with_admin_company.id,
        "company_id": create_admin_company.uuid,
        "query": "SELECT * FROM sds;"
    }


    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_list_results/",  # noqa
        headers=assistant_user_token_headers,
        json=data,
    )

    assert r.status_code == 401


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_post_dynamic_lists_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    normal_user_token_headers,
    create_dynamic_lists_with_admin_company,
    teardown,
) -> None:
    data = {
        "dynamic_list_id": create_dynamic_lists_with_admin_company.id,
        "company_id": create_admin_company.uuid,
        "query": "SELECT * FROM sds;"
    }


    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_list_results/",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )

    assert r.status_code == 401

