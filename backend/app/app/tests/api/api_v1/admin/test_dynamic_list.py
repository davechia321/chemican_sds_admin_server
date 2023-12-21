import datetime

import pytest
from app import crud
from app.core.config import settings
from fastapi.testclient import TestClient


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_post_dynamic_lists_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "name": "test",
        "company_id": create_admin_company.uuid,
        "description": "test",
        "created_by": create_admin_user.uuid,
        "query": "SELECT * FROM sds;"
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists",  # noqa
        headers=superuser_token_headers,
        json=data,
    )

    assert r.status_code == 200

    db_dynamic_list = crud.dynamic_list.get_by_id(db=db, id=r.json()["id"])
    if db_dynamic_list is None:
        assert False
    assert db_dynamic_list.name == data["name"]
    assert db_dynamic_list.description == data["description"]
    assert db_dynamic_list.created_by == data["created_by"]
    assert db_dynamic_list.query == data["query"]
    assert db_dynamic_list.company_id == data["company_id"]


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_post_dynamic_lists_fail_with_superviser_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    teardown,
) -> None:
    data = {
        "name": "test",
        "company_id": create_admin_company.uuid,
        "description": "test",
        "created_by": create_supervisor_user.uuid,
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
    teardown,
) -> None:
    data = {
        "name": "test",
        "company_id": create_admin_company.uuid,
        "description": "test",
        "created_by": create_assistant_user.uuid,
        "query": "SELECT * FROM sds;"
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists",  # noqa
        headers=assistant_user_token_headers,
        json=data,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_post_dynamic_lists_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    normal_user_token_headers,
    teardown,
) -> None:
    data = {
        "name": "test",
        "company_id": create_admin_company.uuid,
        "description": "test",
        "created_by": create_user.uuid,
        "query": "SELECT * FROM sds;"
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_put_dynamic_lists_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    create_dynamic_lists,
    db,
    teardown,
) -> None:
    data = {
        "id": create_dynamic_lists.id,
        "name": "test_change",
        "company_id": create_admin_company.uuid,
        "description": "test_change",
        "created_by": create_admin_user.uuid,
        "query": "SELECT * FROM sds;"
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists/{create_dynamic_lists.id}",  # noqa
        headers=superuser_token_headers,
        json=data,
    )

    assert r.status_code == 200

    db_dynamic_list = crud.dynamic_list.get_by_id(db=db, id=r.json()["id"])
    if db_dynamic_list is None:
        assert False
    assert db_dynamic_list.name == data["name"]
    assert db_dynamic_list.description == data["description"]
    assert db_dynamic_list.created_by == data["created_by"]
    assert db_dynamic_list.query == data["query"]
    assert db_dynamic_list.company_id == data["company_id"]


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_put_dynamic_lists_fail_with_superviser_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    create_dynamic_lists,
    teardown,
) -> None:
    data = {
        "name": "test",
        "company_id": create_admin_company.uuid,
        "description": "test",
        "created_by": create_supervisor_user.uuid,
        "query": "SELECT * FROM sds;"
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists/{create_dynamic_lists.id}",  # noqa
        headers=supervisor_user_token_headers,
        json=data,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_put_dynamic_lists_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    create_dynamic_lists,
    teardown,
) -> None:
    data = {
        "name": "test",
        "company_id": create_admin_company.uuid,
        "description": "test",
        "created_by": create_assistant_user.uuid,
        "query": "SELECT * FROM sds;"
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists/{create_dynamic_lists.id}",  # noqa
        headers=assistant_user_token_headers,
        json=data,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_put_dynamic_lists_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    normal_user_token_headers,
    create_dynamic_lists,
    teardown,
) -> None:
    data = {
        "name": "test",
        "company_id": create_admin_company.uuid,
        "description": "test",
        "created_by": create_user.uuid,
        "query": "SELECT * FROM sds;"
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists/{create_dynamic_lists.id}",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_dynamic_lists_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    create_dynamic_lists,
    db,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists/{create_dynamic_lists.id}",  # noqa
        headers=superuser_token_headers,
    )

    assert r.status_code == 200

    db_dynamic_list = crud.dynamic_list.get_by_id(
        db=db, id=create_dynamic_lists.id)
    assert db_dynamic_list is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_dynamic_lists_fail_with_superviser_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    create_dynamic_lists,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists/{create_dynamic_lists.id}",  # noqa
        headers=supervisor_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_dynamic_lists_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    create_dynamic_lists,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists/{create_dynamic_lists.id}",  # noqa
        headers=assistant_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_dynamic_lists_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    normal_user_token_headers,
    create_dynamic_lists,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists/{create_dynamic_lists.id}",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_dynamic_lists_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    create_dynamic_lists_with_admin_company,
    db,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists?company_id={create_admin_company.uuid}&limit=50&page=0",  # noqa
        headers=superuser_token_headers,
    )

    assert r.status_code == 200
    assert r.json()["total"] == 1
    assert r.json()[
        "items"][0]["id"] == create_dynamic_lists_with_admin_company.id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_dynamic_lists_fail_with_superviser_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    create_dynamic_lists,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists?company_id={create_admin_company.uuid}&limit=50&page=0",  # noqa
        headers=supervisor_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_dynamic_lists_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    create_dynamic_lists,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists?company_id={create_admin_company.uuid}&limit=50&page=0",  # noqa
        headers=assistant_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_dynamic_lists_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    normal_user_token_headers,
    create_dynamic_lists,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists?company_id={create_admin_company.uuid}&limit=50&page=0",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 403
