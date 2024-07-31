import datetime
from types import SimpleNamespace

import pytest
from app.core.config import settings
from fastapi.testclient import TestClient


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_assort_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
            ],
            None,
            None,
        ),
    )
    
    data = {
        "user_id": create_admin_user.uuid,
        "sds_id": create_sds_first_check_processing.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )

    assert r.status_code == 200


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_assort_success_with_manager_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_manager_user,
    request_as_manager,
    teardown,
    mocker
) -> None:
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ADMIN],
                *[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],
            ],
            None,
            None,
        ),
    )
    data = {
        "user_id": create_manager_user.uuid,
        "sds_id": create_sds_first_check_processing.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )

    assert r.status_code == 200


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_assort_success_with_superviser_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_supervisor_user,
    request_as_supervisor,
    teardown,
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
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
            None,
            None,
        ),
    )
    data = {
        "user_id": create_supervisor_user.uuid,
        "sds_id": create_sds_first_check_processing.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )

    assert r.status_code == 200


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_assort_success_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_admin_company,
    create_assistant_user,
    request_as_assistant,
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
    data = {
        "user_id": create_assistant_user.uuid,
        "sds_id": create_sds_first_check_processing.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )

    assert r.status_code == 200


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_assort_fail_with_assistant_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    teardown,
    mocker,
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
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
            None,
            None,
        ),
    )
    data = {
        "user_id": create_admin_user.uuid,
        "sds_id": create_sds_first_check_done.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_logs_assort_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    request_as_customer_company_user,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [],
            None,
            None,
        ),
    )
    data = {
        "user_id": create_user.uuid,
        "sds_id": create_sds_first_check_done.uuid,
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_assorts_success_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    create_assistant_log_assort,
    request_as_assistant,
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
    print(f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts/{create_sds_first_check_done.uuid}")
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts/{create_sds_first_check_done.uuid}",  # noqa
        headers={"Authorization": "Bearer thisismocktoken"},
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
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    create_assistant_log_assort,
    request_as_customer_company_user,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/assorts/{create_sds_first_check_done.uuid}",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    r.json()

    assert r.status_code == 403
