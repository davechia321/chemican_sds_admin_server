import datetime

import pytest
from app.core.config import settings
from fastapi.testclient import TestClient


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_cannot_analysis_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    teardown,
) -> None:
    data = {
        "user_id": create_admin_user.uuid,
        "sds_id": create_sds_first_check_done.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cannot/analysis",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )

    assert r.status_code == 200


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_cannot_analysis_success_with_manager_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_manager_user,
    request_as_manager,
    teardown,
) -> None:
    data = {
        "user_id": create_manager_user.uuid,
        "sds_id": create_sds_first_check_done.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cannot/analysis",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )

    assert r.status_code == 200


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_cannot_analysis_fail_with_superviser_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_supervisor_user,
    request_as_supervisor,
    teardown,
) -> None:
    data = {
        "user_id": create_supervisor_user.uuid,
        "sds_id": create_sds_first_check_done.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cannot/analysis",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_cannot_analysis_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    request_as_customer_company_user,
    teardown,
) -> None:
    data = {
        "user_id": create_assistant_user.uuid,
        "sds_id": create_sds_first_check_done.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cannot/analysis",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_cannot_analysis_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    request_as_customer_company_user,
    teardown,
) -> None:
    data = {
        "user_id": create_user.uuid,
        "sds_id": create_sds_first_check_done.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cannot/analysis",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )

    assert r.status_code == 403
