import datetime

import pytest
from app import crud
from app.constant.enum import LanguageId, StatusId
from app.core.config import settings
from fastapi.testclient import TestClient
from google.cloud import storage


def test_admin_create_en_sds_type_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    language_detect_api_token_headers,
    db,
    teardown,
) -> None:
    resource_name = f"sds/{create_company.uuid}/{create_sds_analisys_completed.timestamp}.{create_sds_analisys_completed.name}"

    storage_client = storage.Client()
    bucket_name = "sds-scan-dev"
    bucket = storage_client.bucket(bucket_name)

    file_path = "app/tests/files/sample_en.pdf"
    blob = bucket.blob(resource_name)
    blob.upload_from_filename(file_path)

    assert create_sds_analisys_completed.status_id == StatusId.ASSORT

    data = {
        "detected_language": "en",
        "is_embedded": True,
        "fee": 0,
        "resource_name": resource_name,
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/",  # noqa
        headers=language_detect_api_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_analisys_completed.uuid
    assert sds_type.language_id == LanguageId.from_name(name=data["detected_language"])

    assert sds_type.fee == 250
    assert sds_type.is_embedded == data["is_embedded"]

    timestamp = create_sds_analisys_completed.timestamp
    name = create_sds_analisys_completed.name

    sds = crud.sds.get_sds_by_timestamp_and_name(db=db, timestamp=timestamp, name=name)
    assert sds.status_id == StatusId.ASSORT_DONE


def test_admin_create_ja_sds_type_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    language_detect_api_token_headers,
    db,
    teardown,
) -> None:
    resource_name = f"sds/{create_company.uuid}/{create_sds_analisys_completed.timestamp}.{create_sds_analisys_completed.name}"

    storage_client = storage.Client()
    bucket_name = "sds-scan-dev"
    bucket = storage_client.bucket(bucket_name)

    file_path = "app/tests/files/sample_ja.pdf"
    blob = bucket.blob(resource_name)
    blob.upload_from_filename(file_path)

    assert create_sds_analisys_completed.status_id == StatusId.ASSORT

    data = {
        "detected_language": "ja",
        "is_embedded": False,
        "fee": 0,
        "resource_name": resource_name,
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/",  # noqa
        headers=language_detect_api_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_analisys_completed.uuid
    assert sds_type.language_id == LanguageId.from_name(name=data["detected_language"])

    assert sds_type.fee == 250
    assert sds_type.is_embedded == data["is_embedded"]

    timestamp = create_sds_analisys_completed.timestamp
    name = create_sds_analisys_completed.name

    sds = crud.sds.get_sds_by_timestamp_and_name(db=db, timestamp=timestamp, name=name)
    assert sds.status_id == StatusId.ASSORT_DONE


def test_admin_create_cn_sds_type_success_dont_change_status(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    language_detect_api_token_headers,
    db,
    teardown,
) -> None:
    resource_name = f"sds/{create_company.uuid}/{create_sds_analisys_completed.timestamp}.{create_sds_analisys_completed.name}"

    storage_client = storage.Client()
    bucket_name = "sds-scan-dev"
    bucket = storage_client.bucket(bucket_name)

    file_path = "app/tests/files/sample_cn.pdf"
    blob = bucket.blob(resource_name)
    blob.upload_from_filename(file_path)

    assert create_sds_analisys_completed.status_id == StatusId.ASSORT

    data = {
        "detected_language": "cn",
        "is_embedded": False,
        "fee": 0,
        "resource_name": resource_name,
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/",  # noqa
        headers=language_detect_api_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_analisys_completed.uuid
    assert sds_type.language_id == LanguageId.from_name(name=data["detected_language"])

    assert sds_type.fee == 0
    assert sds_type.is_embedded == data["is_embedded"]

    timestamp = create_sds_analisys_completed.timestamp
    name = create_sds_analisys_completed.name

    sds = crud.sds.get_sds_by_timestamp_and_name(db=db, timestamp=timestamp, name=name)
    assert sds.status_id == StatusId.ASSORT


def test_admin_create_kr_sds_type_success_dont_change_status(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    language_detect_api_token_headers,
    db,
    teardown,
) -> None:
    resource_name = f"sds/{create_company.uuid}/{create_sds_analisys_completed.timestamp}.{create_sds_analisys_completed.name}"

    storage_client = storage.Client()
    bucket_name = "sds-scan-dev"
    bucket = storage_client.bucket(bucket_name)

    file_path = "app/tests/files/sample_kr.pdf"
    blob = bucket.blob(resource_name)
    blob.upload_from_filename(file_path)

    assert create_sds_analisys_completed.status_id == StatusId.ASSORT

    data = {
        "detected_language": "kr",
        "is_embedded": False,
        "fee": 0,
        "resource_name": resource_name,
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/",  # noqa
        headers=language_detect_api_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_analisys_completed.uuid
    assert sds_type.language_id == LanguageId.from_name(name=data["detected_language"])

    assert sds_type.fee == 0
    assert sds_type.is_embedded == data["is_embedded"]

    timestamp = create_sds_analisys_completed.timestamp
    name = create_sds_analisys_completed.name

    sds = crud.sds.get_sds_by_timestamp_and_name(db=db, timestamp=timestamp, name=name)
    assert sds.status_id == StatusId.ASSORT


def test_admin_create_es_sds_type_success_dont_change_status(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    language_detect_api_token_headers,
    db,
    teardown,
) -> None:
    resource_name = f"sds/{create_company.uuid}/{create_sds_analisys_completed.timestamp}.{create_sds_analisys_completed.name}"

    storage_client = storage.Client()
    bucket_name = "sds-scan-dev"
    bucket = storage_client.bucket(bucket_name)

    file_path = "app/tests/files/sample_es.pdf"
    blob = bucket.blob(resource_name)
    blob.upload_from_filename(file_path)

    assert create_sds_analisys_completed.status_id == StatusId.ASSORT

    data = {
        "detected_language": "es",
        "is_embedded": False,
        "fee": 0,
        "resource_name": resource_name,
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/",  # noqa
        headers=language_detect_api_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_analisys_completed.uuid
    assert sds_type.language_id == LanguageId.from_name(name=data["detected_language"])

    assert sds_type.fee == 0
    assert sds_type.is_embedded == data["is_embedded"]

    timestamp = create_sds_analisys_completed.timestamp
    name = create_sds_analisys_completed.name

    sds = crud.sds.get_sds_by_timestamp_and_name(db=db, timestamp=timestamp, name=name)
    assert sds.status_id == StatusId.ASSORT


def test_admin_create_de_sds_type_success_dont_change_status(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    language_detect_api_token_headers,
    db,
    teardown,
) -> None:
    resource_name = f"sds/{create_company.uuid}/{create_sds_analisys_completed.timestamp}.{create_sds_analisys_completed.name}"

    storage_client = storage.Client()
    bucket_name = "sds-scan-dev"
    bucket = storage_client.bucket(bucket_name)

    file_path = "app/tests/files/sample_de.pdf"
    blob = bucket.blob(resource_name)
    blob.upload_from_filename(file_path)

    assert create_sds_analisys_completed.status_id == StatusId.ASSORT

    data = {
        "detected_language": "de",
        "is_embedded": False,
        "fee": 0,
        "resource_name": resource_name,
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/",  # noqa
        headers=language_detect_api_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_analisys_completed.uuid
    assert sds_type.language_id == LanguageId.from_name(name=data["detected_language"])

    assert sds_type.fee == 0
    assert sds_type.is_embedded == data["is_embedded"]

    timestamp = create_sds_analisys_completed.timestamp
    name = create_sds_analisys_completed.name

    sds = crud.sds.get_sds_by_timestamp_and_name(db=db, timestamp=timestamp, name=name)
    assert sds.status_id == StatusId.ASSORT


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_create_sds_type_failed_with_wrong_token(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    language_detect_api_wrong_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "detected_language": "en",
        "is_embedded": True,
        "fee": 200,
        "resource_name": f"sds/{create_company.uuid}/{create_sds_analisys_completed.timestamp}.{create_sds_analisys_completed.name}",
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/",  # noqa
        headers=language_detect_api_wrong_token_headers,
        json=data,
    )
    assert r.status_code == 401


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_create_sds_type_failed_with_wrong_resource_name(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    language_detect_api_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "detected_language": "en",
        "is_embedded": True,
        "fee": 200,
        "resource_name": f"sds/{create_company.uuid}/1675736311.{create_sds_analisys_completed.name}",
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/",  # noqa
        headers=language_detect_api_token_headers,
        json=data,
    )
    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_success_with_admin(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_superuser,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_completed.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_analisys_completed.uuid}",  # noqa
        headers=superuser_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_analisys_completed.uuid
    assert sds_type.language_id == data["language_id"]
    assert sds_type.fee == data["fee"]
    assert sds_type.is_embedded == data["is_embedded"]


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_success_with_manager(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_manager_user,
    manager_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_completed.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_analisys_completed.uuid}",  # noqa
        headers=manager_user_token_headers,
        json=data,
    )
    assert r.status_code == 200
    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_analisys_completed.uuid
    assert sds_type.language_id == data["language_id"]
    assert sds_type.fee == data["fee"]
    assert sds_type.is_embedded == data["is_embedded"]


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_fail_with_supervisor(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_completed.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_analisys_completed.uuid}",  # noqa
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
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_completed.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_analisys_completed.uuid}",  # noqa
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
    create_sds_analisys_completed,
    create_admin_company,
    normal_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_completed.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_analisys_completed.uuid}",  # noqa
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
    create_sds_analisys_completed,
    create_superuser,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_completed.uuid,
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
    create_sds_analisys_checking,
    create_superuser,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_checking.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_analisys_checking.uuid}",  # noqa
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
    create_sds_analisys_completed,
    create_superuser,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_completed.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_analisys_completed.uuid}/assistant/log/start",  # noqa
        headers=superuser_token_headers,
        json=data,
    )
    assert r.status_code == 200

    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_analisys_completed.uuid
    assert sds_type.language_id == data["language_id"]
    assert sds_type.fee == data["fee"]
    assert sds_type.is_embedded == data["is_embedded"]

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(sds_types) == 1
    assert sds_types[0].user_id == create_superuser["user"].uuid

    sds = crud.sds.get_sds(db=db, uuid=create_sds_analisys_completed.uuid)
    assert sds.status_id == StatusId.FIRST_CHECK_PROCESSING


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_success_with_manager(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_manager_user,
    manager_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_completed.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_analisys_completed.uuid}/assistant/log/start",  # noqa
        headers=manager_user_token_headers,
        json=data,
    )
    assert r.status_code == 200
    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_analisys_completed.uuid
    assert sds_type.language_id == data["language_id"]
    assert sds_type.fee == data["fee"]
    assert sds_type.is_embedded == data["is_embedded"]

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(sds_types) == 1
    assert sds_types[0].user_id == create_manager_user.uuid

    sds = crud.sds.get_sds(db=db, uuid=create_sds_analisys_completed.uuid)
    assert sds.status_id == StatusId.FIRST_CHECK_PROCESSING


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_supervisor(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_completed.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_analisys_completed.uuid}/assistant/log/start",  # noqa
        headers=supervisor_user_token_headers,
        json=data,
    )
    assert r.status_code == 403

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(sds_types) == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_completed.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_analisys_completed.uuid}/assistant/log/start",  # noqa
        headers=assistant_user_token_headers,
        json=data,
    )
    assert r.status_code == 403

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(sds_types) == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    normal_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_completed.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_analisys_completed.uuid}/assistant/log/start",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )
    assert r.status_code == 403

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(sds_types) == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_wrong_uuid(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_superuser,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_completed.uuid,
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
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(sds_types) == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_assistant_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_checking,
    create_superuser,
    superuser_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "id": 1,
        "sds_id": create_sds_analisys_checking.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_analisys_checking.uuid}/assistant/log/start",  # noqa
        headers=superuser_token_headers,
        json=data,
    )
    assert r.status_code == 400

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_checking.uuid
    )
    assert len(sds_types) == 0
