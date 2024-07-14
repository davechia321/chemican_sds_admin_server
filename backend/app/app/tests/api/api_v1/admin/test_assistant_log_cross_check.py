import datetime
from types import SimpleNamespace

import pytest
from app import crud
from app.constant.enum import (Section2GHSCategoryId, Section2GHSItemId,
                               StatusId)
from app.core.config import settings
from fastapi.testclient import TestClient


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_with_sds_status_assistant_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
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
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],],
            None,
            None,
        ),
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id_list=40000",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_log_cross_checks"]) == 1
    assert response["total"] == 1
    for log in response["assistant_log_cross_checks"]:
        assert log["user_id"] == create_assistant_log_cross_check.user_id
        assert log["sds_id"] == create_assistant_log_cross_check.sds_id
        assert log[
            "started_at"
        ] == create_assistant_log_cross_check.started_at.strftime("%Y-%m-%dT%H:%M:%S")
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


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_empty_with_sds_completed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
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
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],],
            None,
            None,
        ),
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id_list=60000",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_log_cross_checks"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_empty_with_sds_processed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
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
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],],
            None,
            None,
        ),
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id_list=50000",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_log_cross_checks"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_empty_with_sds_processing(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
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
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],],
            None,
            None,
        ),
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id_list=10000",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_log_cross_checks"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_empty_with_sds_assistant_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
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
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],],
            None,
            None,
        ),
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id_list=30000",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_log_cross_checks"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_empty_with_sds_analyzed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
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
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],],
            None,
            None,
        ),
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id_list=20000",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_log_cross_checks"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_with_sds_fail_with_other_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_superuser,
    create_supervisor_user,
    create_supervisor_user2,
    create_assistant_log_cross_check,
    request_as_supervisor2,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_supervisor_user2.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],],
            None,
            None,
        ),
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id=20000",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_with_sds_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_superuser,
    create_supervisor_user,
    create_supervisor_user2,
    create_assistant_log_cross_check,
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
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_user.uuid}?page=0&limit=50&status_id=20000",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_with_sds_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_superuser,
    create_assistant_user,
    create_supervisor_user,
    create_assistant_log_cross_check,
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
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_assistant_user.uuid}?page=0&limit=50&status_id=20000",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sdses_with_assistant_log_start_success_with_supervisor_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
    create_assistant_user,
    create_assistant_log,
    request_as_supervisor,
    db,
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
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],],
            None,
            None,
        ),
    )
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_assistant_log_cross_check.id}/end",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == 200

    assistant_logs = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(assistant_logs) == 1
    assert assistant_logs[0].user_id == create_supervisor_user.uuid
    assert assistant_logs[0].sds_id == create_sds_assort.uuid
    assert assistant_logs[0].started_at == datetime.datetime.now()
    assert assistant_logs[0].ended_at == datetime.datetime.now()
    assert assistant_logs[0].deleted_at is None

    sds = crud.sds.get_sds(
        db=db,
        uuid=create_sds_assort.uuid,
        has_product=True,
        has_section1=True,
        has_section2=True,
        has_section3=True,
        has_section8=True,
        has_section8_acgih=True,
        has_section8_jsoh=True,
        has_section8_dnel_dmel=True,
        has_section9=True,
        has_section14=True,
        has_section15=True,
        has_assistant_log=True,
        has_assistant_log_cross_check=True,
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )
    if sds is None:
        raise Exception
    assert sds.status_id == StatusId.SECOND_CHECK_DONE
    assert sds.status_id != create_sds_assort.status_id
    assert sds.uuid == create_sds_assort.uuid
    assert sds.name == create_sds_assort.name
    assert sds.replaced_name == create_sds_assort.replaced_name
    assert sds.timestamp == create_sds_assort.timestamp
    assert sds.company_id == create_sds_assort.company_id
    assert sds.updated_by == create_sds_assort.updated_by
    assert sds.deleted_at == create_sds_assort.deleted_at
    assert sds.published_at == create_sds_assort.published_at
    assert sds.revised_at == create_sds_assort.revised_at
    assert sds.note == create_sds_assort.note

    sds.sds_products[0].sds_section2_list.sort(key=lambda x: x.item_id)
    for j, section2 in enumerate(sds.sds_products[0].sds_section2_list):
        assert section2.item_id == Section2GHSItemId.EXPLOSIVES + 1000 * j
        assert section2.category_id == Section2GHSCategoryId.EXPLOSIVES_UNSTABLE_EXPLOSIVE + 1000 * j

    assert len(sds.sds_products) == len(create_sds_assort.sds_products)
    assert (
        sds.sds_products[0].name == create_sds_assort.sds_products[0].name
    )
    assert (
        sds.sds_products[0].sds_id
        == create_sds_assort.sds_products[0].sds_id
    )
    assert (
        sds.sds_products[0].sds_id
        == create_sds_assort.sds_products[0].sds_id
    )

    assert (
        sds.sds_products[0].sds_section2_label.bomb
        == create_sds_assort.sds_products[0].sds_section2_label.bomb
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire
        == create_sds_assort.sds_products[0].sds_section2_label.fire
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire_circle
        == create_sds_assort.sds_products[0].sds_section2_label.fire_circle
    )
    assert (
        sds.sds_products[0].sds_section2_label.gas
        == create_sds_assort.sds_products[0].sds_section2_label.gas
    )
    assert (
        sds.sds_products[0].sds_section2_label.toxic
        == create_sds_assort.sds_products[0].sds_section2_label.toxic
    )
    assert (
        sds.sds_products[0].sds_section2_label.corrosion
        == create_sds_assort.sds_products[0].sds_section2_label.corrosion
    )
    assert (
        sds.sds_products[0].sds_section2_label.exclamation
        == create_sds_assort.sds_products[0].sds_section2_label.exclamation
    )
    assert (
        sds.sds_products[0].sds_section2_label.health
        == create_sds_assort.sds_products[0].sds_section2_label.health
    )
    assert (
        sds.sds_products[0].sds_section2_label.environment
        == create_sds_assort.sds_products[0].sds_section2_label.environment
    )

    assert len(sds.assistant_log_cross_checks) == 1
    assert (
        sds.assistant_log_cross_checks[0].started_at
        == create_assistant_log_cross_check.started_at
    )
    assert (
        sds.assistant_log_cross_checks[0].user_id
        == create_assistant_log_cross_check.user_id
    )
    assert (
        sds.assistant_log_cross_checks[0].sds_id
        == create_assistant_log_cross_check.sds_id
    )
    assert sds.assistant_log_cross_checks[0].ended_at == datetime.datetime.now(
    )
    assert len(sds.assistant_logs) == 1
    assert sds.assistant_logs[0].started_at == create_assistant_log.started_at
    assert sds.assistant_logs[0].ended_at == create_assistant_log.ended_at
    assert sds.assistant_logs[0].user_id == create_assistant_log.user_id
    assert sds.assistant_logs[0].sds_id == create_assistant_log.sds_id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sdses_with_assistant_log_start_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    request_as_customer_company_user,
    db,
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
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_assistant_log_cross_check.id}/end",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == 403

    # 先にアシスタントデータを登録した方が残っている
    assistant_logs = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(assistant_logs) == 1
    assert assistant_logs[0].user_id == create_supervisor_user.uuid
    assert assistant_logs[0].sds_id == create_sds_assort.uuid
    assert assistant_logs[0].started_at == datetime.datetime.now()
    assert assistant_logs[0].ended_at is None
    assert assistant_logs[0].deleted_at is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sdses_with_assistant_log_start_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    request_as_customer_company_user,
    db,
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
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_assistant_log_cross_check.id}/end",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_cross_checking_log_to_assistant_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log,
    create_assistant_log_cross_check,
    request_as_supervisor,
    db,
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
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],],
            None,
            None,
        ),
    )
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_assistant_log_cross_check.id}/to_assistant_done",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == 200

    assistant_log_cross_checks = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(assistant_log_cross_checks) == 0

    sds = crud.sds.get_sds(
        db=db,
        uuid=create_sds_assort.uuid,
        has_product=True,
        has_section1=True,
        has_section2=True,
        has_section3=True,
        has_section8=True,
        has_section8_acgih=True,
        has_section8_jsoh=True,
        has_section8_dnel_dmel=True,
        has_section9=True,
        has_section14=True,
        has_section15=True,
        has_assistant_log=True,
        has_assistant_log_cross_check=True,
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )
    if sds is None:
        raise Exception
    assert sds.status_id == StatusId.FIRST_CHECK_DONE


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_cross_checking_log_to_assistant_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log,
    create_assistant_log_cross_check,
    request_as_supervisor,
    db,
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
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_SUPERVISOR],],
            None,
            None,
        ),
    )
    data = {
        "user_id": create_supervisor_user.uuid,
        "sds_id": create_sds_assort.uuid,
        "assistant_log_cross_check_id": create_assistant_log_cross_check.id,
        "comment": "test",
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_assistant_log_cross_check.id}/to_assistant_checking",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == 200

    assistant_log_cross_checks = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(assistant_log_cross_checks) == 0

    sds = crud.sds.get_sds(
        db=db,
        uuid=create_sds_assort.uuid,
        has_product=True,
        has_section1=True,
        has_section2=True,
        has_section3=True,
        has_section8=True,
        has_section8_acgih=True,
        has_section8_jsoh=True,
        has_section8_dnel_dmel=True,
        has_section9=True,
        has_section14=True,
        has_section15=True,
        has_assistant_log=True,
        has_assistant_log_cross_check=True,
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )
    if sds is None:
        raise Exception
    assert sds.status_id == StatusId.FIRST_CHECK_PROCESSING

    assistant_logs = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(assistant_logs) == 1
    assert assistant_logs[0].ended_at is None

    assistant_logs_cross_check_comment = crud.assistant_log_cross_check_comment.get_multi_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid)

    assert assistant_logs_cross_check_comment[-1].user_id == create_supervisor_user.uuid
    assert assistant_logs_cross_check_comment[-1].sds_id == create_sds_assort.uuid
    assert assistant_logs_cross_check_comment[-1].comment == "test"
