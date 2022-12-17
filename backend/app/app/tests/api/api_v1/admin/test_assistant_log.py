import datetime

import pytest
from app.core.config import settings
from fastapi.testclient import TestClient


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_with_sds(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant_users/{create_assistant_user.uuid}",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_logs"]) == 1
    for log in response["assistant_logs"]:
        assert log["user_id"] == create_assistant_log.user_id
        assert log["sds_id"] == create_assistant_log.sds_id
        assert log["started_at"] == create_assistant_log.started_at.strftime(
            "%Y-%m-%dT%H:%M:%S"
        )
        assert log["ended_at"] is None

        assert log["sds"]["uuid"] == create_sds_analisys_completed.uuid
        assert log["sds"]["name"] == create_sds_analisys_completed.name
        assert log["sds"]["timestamp"] == create_sds_analisys_completed.timestamp
        assert log["sds"]["company_id"] == create_sds_analisys_completed.company_id
        assert log["sds"][
            "published_at"
        ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert log["sds"]["status_id"] == create_sds_analisys_completed.status_id
        assert log["sds"]["updated_by"] == create_sds_analisys_completed.updated_by
        assert log["sds"]["note"] == create_sds_analisys_completed.note
        assert log["sds"][
            "revised_at"
        ] == create_sds_analisys_completed.revised_at.strftime("%Y-%m-%d")
        assert log["sds"]["id"] == create_sds_analisys_completed.id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_with_sds_fail_with_other_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_superuser,
    create_assistant_user,
    create_assistant_user2,
    create_assistant_log,
    assistant_user2_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant_users/{create_assistant_user.uuid}",  # noqa
        headers=assistant_user2_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_count_assistant_logs_with_sds(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant_users/{create_assistant_user.uuid}/count",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert response["total"] == 1


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_count_assistant_logs_with_other_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    create_assistant_user2,
    create_assistant_log,
    assistant_user2_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant_users/{create_assistant_user2.uuid}/count",  # noqa
        headers=assistant_user2_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_count_assistant_logs_with_sds_fail_with_other_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_superuser,
    create_assistant_user,
    create_assistant_user2,
    create_assistant_log,
    assistant_user2_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant_users/{create_assistant_user.uuid}/count",  # noqa
        headers=assistant_user2_token_headers,
    )

    assert r.status_code == 403
