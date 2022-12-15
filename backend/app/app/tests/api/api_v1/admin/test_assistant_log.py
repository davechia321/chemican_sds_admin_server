import datetime

import pytest
from fastapi.testclient import TestClient

from app.core.config import settings


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_with_file(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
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
        assert log["file_id"] == create_assistant_log.file_id
        assert log["started_at"] == create_assistant_log.started_at.strftime(
            "%Y-%m-%dT%H:%M:%S"
        )
        assert log["ended_at"] is None

        assert log["file"]["uuid"] == create_file_analisys_completed.uuid
        assert log["file"]["name"] == create_file_analisys_completed.name
        assert log["file"]["timestamp"] == create_file_analisys_completed.timestamp
        assert log["file"]["company_id"] == create_file_analisys_completed.company_id
        assert log["file"][
            "published_at"
        ] == create_file_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert log["file"]["status_id"] == create_file_analisys_completed.status_id
        assert log["file"]["country"] == create_file_analisys_completed.country
        assert log["file"]["user_id"] == create_file_analisys_completed.user_id
        assert log["file"]["note"] == create_file_analisys_completed.note
        assert log["file"][
            "revised_at"
        ] == create_file_analisys_completed.revised_at.strftime("%Y-%m-%d")
        assert log["file"]["id"] == create_file_analisys_completed.id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_with_file_fail_with_other_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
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
def test_count_assistant_logs_with_file(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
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
    create_file_analisys_completed,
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
def test_count_assistant_logs_with_file_fail_with_other_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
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
