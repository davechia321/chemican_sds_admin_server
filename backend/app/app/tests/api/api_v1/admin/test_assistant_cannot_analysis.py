import datetime

import pytest
from app.core.config import settings
from fastapi.testclient import TestClient
from app import crud


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_cannot_analysis_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    teardown,
) -> None:
    data = {
        "user_id": create_admin_user.uuid,
        "sds_id": create_sds_analisys_assistant_done.uuid,
        "comment": "test"
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cannot/analysis",  # noqa
        headers=superuser_token_headers,
        json=data,
    )

    assert r.status_code == 200


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_cannot_analysis_success_with_manager_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    create_manager_user,
    manager_user_token_headers,
    teardown,
) -> None:
    data = {
        "user_id": create_manager_user.uuid,
        "sds_id": create_sds_analisys_assistant_done.uuid,
        "comment": "test"
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cannot/analysis",  # noqa
        headers=manager_user_token_headers,
        json=data,
    )

    assert r.status_code == 200


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_cannot_analysis_fail_with_superviser_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    teardown,
) -> None:
    data = {
        "user_id": create_supervisor_user.uuid,
        "sds_id": create_sds_analisys_assistant_done.uuid,
        "comment": "test"
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cannot/analysis",  # noqa
        headers=supervisor_user_token_headers,
        json=data,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_cannot_analysis_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    teardown,
) -> None:
    data = {
        "user_id": create_assistant_user.uuid,
        "sds_id": create_sds_analisys_assistant_done.uuid,
        "comment": "test"
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cannot/analysis",  # noqa
        headers=assistant_user_token_headers,
        json=data,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_cannot_analysis_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    normal_user_token_headers,
    teardown,
) -> None:
    data = {
        "user_id": create_user.uuid,
        "sds_id": create_sds_analisys_assistant_done.uuid,
        "comment": "test"
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cannot/analysis",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )

    assert r.status_code == 403