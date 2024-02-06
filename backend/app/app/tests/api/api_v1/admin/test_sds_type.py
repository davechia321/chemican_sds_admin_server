import datetime

import pytest
from app import crud
from app.constant.enum import LanguageId, StatusId
from app.core.config import settings
from fastapi.testclient import TestClient
from google.cloud import storage


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_success_with_admin(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_superuser,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}",  # noqa
        headers=superuser_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_assort.uuid
    assert sds_type.language_id == data["language_id"]
    assert sds_type.fee == data["fee"]
    assert sds_type.is_embedded == data["is_embedded"]


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_success_with_manager(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_manager_user,
    manager_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}",  # noqa
        headers=manager_user_token_headers,
        json=data,
    )
    assert r.status_code == 200
    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_assort.uuid
    assert sds_type.language_id == data["language_id"]
    assert sds_type.fee == data["fee"]
    assert sds_type.is_embedded == data["is_embedded"]


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_fail_with_supervisor(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}",  # noqa
        headers=supervisor_user_token_headers,
        json=data,
    )
    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_fail_with_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}",  # noqa
        headers=assistant_user_token_headers,
        json=data,
    )
    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    normal_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )
    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_fail_with_wrong_uuid(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_superuser,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/wronguuid",  # noqa
        headers=superuser_token_headers,
        json=data,
    )
    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_fail_with_assistant_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_superuser,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_first_check_processing.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_first_check_processing.uuid}",  # noqa
        headers=superuser_token_headers,
        json=data,
    )
    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_success_and_assistant_log_start_with_admin(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_superuser,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=superuser_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_assort.uuid
    assert sds_type.language_id == data["language_id"]
    assert sds_type.fee == data["fee"]
    assert sds_type.is_embedded == data["is_embedded"]

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(sds_types) == 1
    assert sds_types[0].user_id == create_superuser["user"].uuid

    sds = crud.sds.get_sds(db=db, uuid=create_sds_assort.uuid)
    assert sds.status_id == StatusId.FIRST_CHECK_PROCESSING


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_success_with_manager(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_manager_user,
    manager_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=manager_user_token_headers,
        json=data,
    )
    assert r.status_code == 200
    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_assort.uuid
    assert sds_type.language_id == data["language_id"]
    assert sds_type.fee == data["fee"]
    assert sds_type.is_embedded == data["is_embedded"]

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(sds_types) == 1
    assert sds_types[0].user_id == create_manager_user.uuid

    sds = crud.sds.get_sds(db=db, uuid=create_sds_assort.uuid)
    assert sds.status_id == StatusId.FIRST_CHECK_PROCESSING


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_supervisor(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=supervisor_user_token_headers,
        json=data,
    )
    assert r.status_code == 403

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(sds_types) == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=assistant_user_token_headers,
        json=data,
    )
    assert r.status_code == 403

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(sds_types) == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    normal_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )
    assert r.status_code == 403

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(sds_types) == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_wrong_uuid(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_superuser,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/wronguuid/assistant/log/start",  # noqa
        headers=superuser_token_headers,
        json=data,
    )
    assert r.status_code == 400

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(sds_types) == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_assistant_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_superuser,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_first_check_processing.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_first_check_processing.uuid}/assistant/log/start",  # noqa
        headers=superuser_token_headers,
        json=data,
    )
    assert r.status_code == 400

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_first_check_processing.uuid
    )
    assert len(sds_types) == 0