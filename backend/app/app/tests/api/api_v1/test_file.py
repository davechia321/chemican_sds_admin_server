import json

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.constant.enum import StatusId
from app.core.config import settings
from app.crud import crud_file
from app.tests.constant.sds import sds_data
from app.tests.constant.seed import customer_company_file_whole_text


def test_update_file_from_cloud_functions_success(
    client: TestClient,
    create_company,
    create_user,
    create_file_analisys_completed,
    db: Session,
    teardown,
) -> None:
    data = {
        "result": json.dumps(sds_data),
        "status_id": 20000,
        "whole_text": customer_company_file_whole_text,
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/files/{create_file_analisys_completed.uuid}/cloud-functions",  # noqa
        data=data,
    )
    updated_file = crud_file.file.get_file(
        db=db, uuid=create_file_analisys_completed.uuid
    )

    assert r.status_code == 200

    assert updated_file.uuid == create_file_analisys_completed.uuid
    assert updated_file.name == create_file_analisys_completed.name
    assert updated_file.timestamp == create_file_analisys_completed.timestamp
    assert updated_file.published_at == create_file_analisys_completed.published_at
    assert updated_file.company_id == create_file_analisys_completed.company_id
    assert updated_file.user_id == create_file_analisys_completed.user_id
    # status_idはPRCESSEDに変更されているはず
    assert updated_file.status_id == StatusId.PROCESSED
    assert updated_file.deleted_at == create_file_analisys_completed.deleted_at
    assert updated_file.country == create_file_analisys_completed.country
    assert updated_file.note == create_file_analisys_completed.note

    assert updated_file.sds.uuid == create_file_analisys_completed.sds.uuid
    assert updated_file.sds.company_id == create_file_analisys_completed.sds.company_id
    assert updated_file.sds.file_id == create_file_analisys_completed.sds.file_id
    # sds_dataに変更されているはず
    assert updated_file.sds.data == sds_data
    assert updated_file.sds.deleted_at == create_file_analisys_completed.sds.deleted_at
    assert updated_file.sds.whole_text == customer_company_file_whole_text
    assert (
        updated_file.sds.company_name == create_file_analisys_completed.sds.company_name
    )


def test_update_file_from_cloud_functions_fail_wrong_uuid(
    client: TestClient,
    create_company,
    create_user,
    create_file_analisys_completed,
    db: Session,
    teardown,
) -> None:
    data = {
        "result": json.dumps(sds_data),
        "status_id": 20000,
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/files/wrong-uuid/cloud-functions",  # noqa
        data=data,
    )

    assert r.status_code == 400


def test_update_file_from_cloud_functions_fail_wrong_data_format(
    client: TestClient,
    create_company,
    create_user,
    create_file_analisys_completed,
    db: Session,
    teardown,
) -> None:
    data = {
        "result": "this is not json dumps string",
        "status_id": 20000,
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/files/{create_file_analisys_completed.uuid}/cloud-functions",  # noqa
        data=data,
    )

    assert r.status_code == 400


def test_upload_sds_demo_success(
    client: TestClient,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/files/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )
    resData = r.json()

    assert r.status_code == 200
    assert resData["data"] == sds_data


def test_upload_sds_demo_fail_with_request_error_at_sds_scan_api(
    client: TestClient,
    mock_get_scan_data_bad_request,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/files/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )

    assert r.status_code == 400


def test_upload_sds_demo_fail_with_request_error_at_storage_api(
    client: TestClient,
    mock_get_scan_data,
    mock_google_storage_upload_fail,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/files/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )

    assert r.status_code == 400


def test_upload_sds_demo_success_maximum_size(
    client: TestClient,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/5m.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/files/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )
    resData = r.json()

    assert r.status_code == 200
    assert resData["data"] == sds_data


def test_upload_sds_demo_fail_over_maximum_size(
    client: TestClient,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/5_1m.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/files/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )

    assert r.status_code == 400
