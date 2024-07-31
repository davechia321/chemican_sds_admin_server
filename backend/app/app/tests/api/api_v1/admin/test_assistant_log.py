from datetime import datetime, timezone
import uuid
from types import SimpleNamespace
from typing import Optional

import pytest
from app import crud, schemas
from app.constant.enum import StatusId, RoleId, PlanId
from app.core.config import settings
from app.tests.utils.utils import random_email
from app.models.assistant_log import AssistantLog
from app.models.assistant_log_cross_check import AssistantLogCrossCheck

from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["fetch_status_id", "sds_status_id", "expected_status", "expected_assistant_log_length"],
    [
      pytest.param(StatusId.FIRST_CHECK_PROCESSING, StatusId.FIRST_CHECK_PROCESSING, status.HTTP_200_OK, 1, id="success"),
      pytest.param(StatusId.FIRST_CHECK_DONE, StatusId.FIRST_CHECK_PROCESSING, status.HTTP_200_OK, 0, id="success"),
    ],
)
def test_get_assistant_logs(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    db: Session,
    teardown,
    fetch_status_id,
    sds_status_id,
    expected_status,
    expected_assistant_log_length,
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
    user_in = schemas.AdminUserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.USER_ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.admin_user.create(db, obj_in=user_in)  # noqa: F841

    crud.sds.update_sds_status_id(
        db=db,
        sds_id=create_sds_first_check_done.uuid,
        obj_in=schemas.SdsUpdateStatusId(status_id=sds_status_id),
    )

    assistant_log_in = schemas.AssistantLogCreate(
        user_id=admin_uuid,
        sds_id=create_sds_first_check_done.uuid,
        started_at=datetime.now(),
    )
    assistant_log = crud.assistant_log.create(db, obj_in=assistant_log_in)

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
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],],
            None,
            None,
        ),
    )

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{admin_uuid}?page=0&limit=50&status_id_list={fetch_status_id}",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    response = r.json()

    assert r.status_code == expected_status
    assert len(response["assistant_logs"]) == expected_assistant_log_length
    assert response["total"] == expected_assistant_log_length
    for log in response["assistant_logs"]:
        assert log["user_id"] == admin_uuid
        assert log["sds_id"] == create_sds_first_check_done.uuid
        assert log["started_at"] == assistant_log.started_at.strftime(
            "%Y-%m-%dT%H:%M:%S"
        )
        assert log["ended_at"] is None


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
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
    request_as_supervisor2,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_assistant_user2.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
            None,
            None,
        ),
    )

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user.uuid}?page=0&limit=50&status_id=20000",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert r.status_code == 403


# このAPIはもう使ってないので、テストと一緒に削除する
@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_count_assistant_logs_with_sds(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    request_as_customer_company_user,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_assistant_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
            None,
            None,
        ),
    )

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user.uuid}/count",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    response = r.json()

    assert r.status_code == 200
    assert response["total"] == 1


# このAPIはもう使ってないので、テストと一緒に削除する
@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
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
    request_as_supervisor2,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_assistant_user2.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
            None,
            None,
        ),
    )

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user2.uuid}/count",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    response = r.json()

    assert r.status_code == 200
    assert response["total"] == 0


# このAPIはもう使ってないので、テストと一緒に削除する
@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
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
    request_as_supervisor2,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_assistant_user2.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
            None,
            None,
        ),
    )

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_user.uuid}/count",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert r.status_code == 403


# このAPIはもう使ってないので、テストと一緒に削除する
@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_delete_assistant_logs_with_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    request_as_customer_company_user,
    teardown,
    db,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_assistant_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
            None,
            None,
        ),
    )

    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_log.id}",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assistant_log = crud.assistant_log.get_by_id(db=db, id=create_assistant_log.id)

    assert r.status_code == 200
    assert assistant_log is None


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_update_assistant_logs_end_success_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    request_as_customer_company_user,
    teardown,
    mocker,
    db,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_assistant_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
            None,
            None,
        ),
    )

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_log.id}/end",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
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
    assert assistant_log.ended_at == datetime.now()


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_update_assistant_logs_end_success_with_supervisor(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_with_supervisor,
    request_as_supervisor,
    teardown,
    db,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_supervisor_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],
            ],
            None,
            None,
        ),
    )

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_log_with_supervisor.id}/end",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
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
    assert assistant_log.ended_at == datetime.now()

    assistant_log_cross_checks:Optional[AssistantLogCrossCheck] = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_assistant_log_with_supervisor.sds_id
    ) # type: ignore
    assert assistant_log_cross_checks is not None
    assistant_log_cross_check = assistant_log_cross_checks[0]
    assert assistant_log_cross_check.sds_id == create_assistant_log_with_supervisor.sds_id
    assert assistant_log_cross_check.user_id == create_assistant_log_with_supervisor.user_id
    assert assistant_log_cross_check.started_at == datetime.now()
    assert assistant_log_cross_check.ended_at == datetime.now()

    sds = crud.sds.get_sds(db=db, uuid=create_assistant_log_with_supervisor.sds_id)
    assert sds is not None
    assert sds.status_id == StatusId.SECOND_CHECK_DONE


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_update_assistant_logs_end_success_with_manager(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_manager_user,
    create_assistant_log_with_manager,
    request_as_manager,
    teardown,
    db,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_manager_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_MANAGER],
            ],
            None,
            None,
        ),
    )

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_log_with_manager.id}/end",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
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
    assert assistant_log.ended_at == datetime.now()

    assistant_log_cross_checks:Optional[AssistantLogCrossCheck] = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_assistant_log_with_manager.sds_id
    ) # type: ignore
    assert assistant_log_cross_checks is not None
    assistant_log_cross_check = assistant_log_cross_checks[0]
    assert assistant_log_cross_check.sds_id == create_assistant_log_with_manager.sds_id
    assert assistant_log_cross_check.user_id == create_assistant_log_with_manager.user_id
    assert assistant_log_cross_check.started_at == datetime.now()
    assert assistant_log_cross_check.ended_at == datetime.now()

    sds = crud.sds.get_sds(db=db, uuid=create_assistant_log_with_manager.sds_id)
    assert sds is not None
    assert sds.status_id == StatusId.SECOND_CHECK_DONE


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_update_assistant_logs_end_success_with_admin(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_admin_user,
    create_assistant_log_with_admin,
    request_as_admin,
    teardown,
    mocker,
    db,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_admin_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_MANAGER],
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
            ],
            None,
            None,
        ),
    )

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_log_with_admin.id}/end",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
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
    assert assistant_log.ended_at == datetime.now()

    assistant_log_cross_checks:Optional[AssistantLogCrossCheck] = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_assistant_log_with_admin.sds_id
    ) # type: ignore
    assert assistant_log_cross_checks is not None
    assistant_log_cross_check = assistant_log_cross_checks[0]
    assert assistant_log_cross_check.sds_id == create_assistant_log_with_admin.sds_id
    assert assistant_log_cross_check.user_id == create_assistant_log_with_admin.user_id
    assert assistant_log_cross_check.started_at == datetime.now()
    assert assistant_log_cross_check.ended_at == datetime.now()

    sds = crud.sds.get_sds(db=db, uuid=create_assistant_log_with_admin.sds_id)
    assert sds is not None
    assert sds.status_id == StatusId.SECOND_CHECK_DONE


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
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
    request_as_customer_company_user,
    teardown,
    db,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_assistant_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
            None,
            None,
        ),
    )

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/{create_assistant_log.id}/end",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_update_assistant_logs_end_fail_with_wrong_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    request_as_customer_company_user,
    teardown,
    db,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_assistant_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
            None,
            None,
        ),
    )

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/logs/0/end",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert r.status_code == 400
