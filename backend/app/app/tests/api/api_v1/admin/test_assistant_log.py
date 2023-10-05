import datetime
from typing import Optional

import pytest
from app import crud
from app.constant.enum import StatusId
from app.core.config import settings
from app.models.assistant_log import AssistantLog
from app.models.assistant_log_cross_check import AssistantLogCrossCheck
from fastapi.testclient import TestClient


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_with_sds_status_assistant_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user.uuid}?page=0&limit=50&status_id_list=40000",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_logs"]) == 1
    assert response["total"] == 1
    for log in response["assistant_logs"]:
        assert log["user_id"] == create_assistant_log.user_id
        assert log["sds_id"] == create_assistant_log.sds_id
        assert log["started_at"] == create_assistant_log.started_at.strftime(
            "%Y-%m-%dT%H:%M:%S"
        )
        assert log["ended_at"] is None

        assert log["sds"]["uuid"] == create_sds_first_check_done.uuid
        assert log["sds"]["name"] == create_sds_first_check_done.name
        assert log["sds"]["timestamp"] == create_sds_first_check_done.timestamp
        assert log["sds"]["company_id"] == create_sds_first_check_done.company_id
        assert log["sds"][
            "published_at"
        ] == create_sds_first_check_done.published_at.strftime("%Y-%m-%d")
        assert log["sds"]["status_id"] == create_sds_first_check_done.status_id
        assert log["sds"]["updated_by"] == create_sds_first_check_done.updated_by
        assert log["sds"]["note"] == create_sds_first_check_done.note
        assert log["sds"][
            "revised_at"
        ] == create_sds_first_check_done.revised_at.strftime("%Y-%m-%d")
        assert log["sds"]["id"] == create_sds_first_check_done.id
        assert len(log["sds"]["sds_products"]) == 0
        assert len(log["sds"]["assistant_logs"]) == 0
        assert len(log["sds"]["sds_section9_list"]) == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_empty_with_sds_completed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user.uuid}?page=0&limit=50&status_id_list=60000",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_logs"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_empty_with_sds_processed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user.uuid}?page=0&limit=50&status_id_list=50000",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_logs"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_empty_with_sds_processing(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user.uuid}?page=0&limit=50&status_id_list=10000",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_logs"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_empty_with_sds_assistant_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user.uuid}?page=0&limit=50&status_id_list=30000",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_logs"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_empty_with_sds_analyzed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user.uuid}?page=0&limit=50&status_id_list=20000",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_logs"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_with_sds_fail_with_other_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_superuser,
    create_assistant_user,
    create_assistant_user2,
    create_assistant_log,
    assistant_user2_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user.uuid}?page=0&limit=50&status_id=20000",  # noqa
        headers=assistant_user2_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_count_assistant_logs_with_sds(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user.uuid}/count",  # noqa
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
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    create_assistant_user2,
    create_assistant_log,
    assistant_user2_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user2.uuid}/count",  # noqa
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
    create_sds_assort,
    create_superuser,
    create_assistant_user,
    create_assistant_user2,
    create_assistant_log,
    assistant_user2_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user.uuid}/count",  # noqa
        headers=assistant_user2_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_assistant_logs_with_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    teardown,
    db,
) -> None:

    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_log.id}",  # noqa
        headers=assistant_user_token_headers,
    )

    assistant_log = crud.assistant_log.get_by_id(db=db, id=create_assistant_log.id)

    assert r.status_code == 200
    assert assistant_log is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_assistant_logs_end_success_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    teardown,
    db,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_log.id}/end",  # noqa
        headers=assistant_user_token_headers,
    )

    assert r.status_code == 200
    assistant_log: Optional[AssistantLog] = (
        db.query(AssistantLog)
        .filter(AssistantLog.id == create_assistant_log.id)
        .first()
    )
    if assistant_log is None:
        raise Exception("AssistantLog not found")
    assert assistant_log.id == create_assistant_log.id
    assert assistant_log.sds_id == create_assistant_log.sds_id
    assert assistant_log.user_id == create_assistant_log.user_id
    assert assistant_log.started_at == create_assistant_log.started_at
    assert assistant_log.ended_at == datetime.datetime.now()


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_assistant_logs_end_success_with_supervisor(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_with_supervisor,
    supervisor_user_token_headers,
    teardown,
    db,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_log_with_supervisor.id}/end",  # noqa
        headers=supervisor_user_token_headers,
    )

    assert r.status_code == 200
    assistant_log: Optional[AssistantLog] = (
        db.query(AssistantLog)
        .filter(AssistantLog.id == create_assistant_log_with_supervisor.id)
        .first()
    )
    if assistant_log is None:
        raise Exception("AssistantLog not found")
    assert assistant_log.id == create_assistant_log_with_supervisor.id
    assert assistant_log.sds_id == create_assistant_log_with_supervisor.sds_id
    assert assistant_log.user_id == create_assistant_log_with_supervisor.user_id
    assert assistant_log.started_at == create_assistant_log_with_supervisor.started_at
    assert assistant_log.ended_at == datetime.datetime.now()

    assistant_log_cross_checks:Optional[AssistantLogCrossCheck] = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_assistant_log_with_supervisor.sds_id
    ) # type: ignore
    assert assistant_log_cross_checks is not None
    assistant_log_cross_check = assistant_log_cross_checks[0]
    assert assistant_log_cross_check.sds_id == create_assistant_log_with_supervisor.sds_id
    assert assistant_log_cross_check.user_id == create_assistant_log_with_supervisor.user_id
    assert assistant_log_cross_check.started_at == datetime.datetime.now()
    assert assistant_log_cross_check.ended_at == datetime.datetime.now()

    sds = crud.sds.get_sds(db=db, uuid=create_assistant_log_with_supervisor.sds_id)
    assert sds is not None
    assert sds.status_id == StatusId.SECOND_CHECK_DONE


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_assistant_logs_end_success_with_manager(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_manager_user,
    create_assistant_log_with_manager,
    manager_user_token_headers,
    teardown,
    db,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_log_with_manager.id}/end",  # noqa
        headers=manager_user_token_headers,
    )

    assert r.status_code == 200
    assistant_log: Optional[AssistantLog] = (
        db.query(AssistantLog)
        .filter(AssistantLog.id == create_assistant_log_with_manager.id)
        .first()
    )
    if assistant_log is None:
        raise Exception("AssistantLog not found")
    assert assistant_log.id == create_assistant_log_with_manager.id
    assert assistant_log.sds_id == create_assistant_log_with_manager.sds_id
    assert assistant_log.user_id == create_assistant_log_with_manager.user_id
    assert assistant_log.started_at == create_assistant_log_with_manager.started_at
    assert assistant_log.ended_at == datetime.datetime.now()

    assistant_log_cross_checks:Optional[AssistantLogCrossCheck] = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_assistant_log_with_manager.sds_id
    ) # type: ignore
    assert assistant_log_cross_checks is not None
    assistant_log_cross_check = assistant_log_cross_checks[0]
    assert assistant_log_cross_check.sds_id == create_assistant_log_with_manager.sds_id
    assert assistant_log_cross_check.user_id == create_assistant_log_with_manager.user_id
    assert assistant_log_cross_check.started_at == datetime.datetime.now()
    assert assistant_log_cross_check.ended_at == datetime.datetime.now()

    sds = crud.sds.get_sds(db=db, uuid=create_assistant_log_with_manager.sds_id)
    assert sds is not None
    assert sds.status_id == StatusId.SECOND_CHECK_DONE


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_assistant_logs_end_success_with_admin(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_admin_user,
    create_assistant_log_with_admin,
    superuser_token_headers,
    teardown,
    db,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_log_with_admin.id}/end",  # noqa
        headers=superuser_token_headers,
    )

    assert r.status_code == 200
    assistant_log: Optional[AssistantLog] = (
        db.query(AssistantLog)
        .filter(AssistantLog.id == create_assistant_log_with_admin.id)
        .first()
    )
    if assistant_log is None:
        raise Exception("AssistantLog not found")
    assert assistant_log.id == create_assistant_log_with_admin.id
    assert assistant_log.sds_id == create_assistant_log_with_admin.sds_id
    assert assistant_log.user_id == create_assistant_log_with_admin.user_id
    assert assistant_log.started_at == create_assistant_log_with_admin.started_at
    assert assistant_log.ended_at == datetime.datetime.now()

    assistant_log_cross_checks:Optional[AssistantLogCrossCheck] = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_assistant_log_with_admin.sds_id
    ) # type: ignore
    assert assistant_log_cross_checks is not None
    assistant_log_cross_check = assistant_log_cross_checks[0]
    assert assistant_log_cross_check.sds_id == create_assistant_log_with_admin.sds_id
    assert assistant_log_cross_check.user_id == create_assistant_log_with_admin.user_id
    assert assistant_log_cross_check.started_at == datetime.datetime.now()
    assert assistant_log_cross_check.ended_at == datetime.datetime.now()

    sds = crud.sds.get_sds(db=db, uuid=create_assistant_log_with_admin.sds_id)
    assert sds is not None
    assert sds.status_id == StatusId.SECOND_CHECK_DONE


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_assistant_logs_end_fail_with_cross_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_admin_company,
    create_sds_second_check_processing,
    create_assistant_user,
    create_supervisor_user,
    create_assistant_log,
    create_assistant_log_cross_check,
    assistant_user_token_headers,
    teardown,
    db,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_log.id}/end",  # noqa
        headers=assistant_user_token_headers,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_assistant_logs_end_fail_with_wrong_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    teardown,
    db,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/0/end",  # noqa
        headers=assistant_user_token_headers,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_assistant_logs_end_fail_from_other_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_assistant_user,
    create_assistant_user2,
    create_assistant_log,
    assistant_user2_token_headers,
    teardown,
    db,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_log.id}/end",  # noqa
        headers=assistant_user2_token_headers,
    )

    assert r.status_code == 403
