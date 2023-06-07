import datetime

import pytest
from fastapi.testclient import TestClient

from app.core.config import settings


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_assort_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_checking,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    teardown,
) -> None:
    data = {
        "user_id": create_admin_user.uuid,
        "sds_id": create_sds_analisys_checking.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts",  # noqa
        headers=superuser_token_headers,
        json=data,
    )

    assert r.status_code == 200


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_assort_success_with_manager_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_checking,
    create_admin_company,
    create_manager_user,
    manager_user_token_headers,
    teardown,
) -> None:
    data = {
        "user_id": create_manager_user.uuid,
        "sds_id": create_sds_analisys_checking.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts",  # noqa
        headers=manager_user_token_headers,
        json=data,
    )

    assert r.status_code == 200


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_assort_success_with_superviser_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_checking,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    teardown,
) -> None:
    data = {
        "user_id": create_supervisor_user.uuid,
        "sds_id": create_sds_analisys_checking.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts",  # noqa
        headers=supervisor_user_token_headers,
        json=data,
    )

    assert r.status_code == 200


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_assort_success_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_checking,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    teardown,
) -> None:
    data = {
        "user_id": create_assistant_user.uuid,
        "sds_id": create_sds_analisys_checking.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts",  # noqa
        headers=assistant_user_token_headers,
        json=data,
    )

    assert r.status_code == 200


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_assort_fail_with_assistant_done(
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
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts",  # noqa
        headers=superuser_token_headers,
        json=data,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_assort_fail_with_normal_user(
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
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_assorts_success_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    create_assistant_user,
    create_assistant_log_assort,
    assistant_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts/{create_sds_analisys_assistant_done.uuid}",  # noqa
        headers=assistant_user_token_headers,
    )

    response = r.json()

    assert r.status_code == 200
    assert len(response) == 1


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_assorts_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    create_assistant_user,
    create_assistant_log_assort,
    normal_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts/{create_sds_analisys_assistant_done.uuid}",  # noqa
        headers=normal_user_token_headers,
    )

    r.json()

    assert r.status_code == 403
