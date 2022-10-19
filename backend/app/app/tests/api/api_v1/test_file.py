import json

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.crud import crud_file
from app.constant.enum import StatusId
from app.core.config import settings
from app.tests.constant.sds import sds_data


def test_update_file_from_cloud_functions_success(
    client: TestClient,
    create_company,
    create_user,
    create_file,
    db: Session,
    teardown,
) -> None:
    data = {
        "result": json.dumps(sds_data),
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/files/{create_file.uuid}/cloud-functions",  # noqa
        data=data,
    )
    updated_file = crud_file.file.get_file(db=db, uuid=create_file.uuid)

    assert r.status_code == 200

    assert updated_file.uuid == create_file.uuid
    assert updated_file.name == create_file.name
    assert updated_file.timestamp == create_file.timestamp
    assert updated_file.published_at == create_file.published_at
    assert updated_file.company_id == create_file.company_id
    # status_idはPRCESSEDに変更されているはず
    assert updated_file.status_id == StatusId.PROCESSED
    assert updated_file.deleted_at == create_file.deleted_at

    assert updated_file.sds.uuid == create_file.sds.uuid
    assert updated_file.sds.company_id == create_file.sds.company_id
    assert updated_file.sds.file_id == create_file.sds.file_id
    # sds_dataに変更されているはず
    assert updated_file.sds.data == sds_data
    assert updated_file.sds.deleted_at == create_file.sds.deleted_at


def test_update_file_from_cloud_functions_fail_wrong_uuid(
    client: TestClient,
    create_company,
    create_user,
    create_file,
    db: Session,
    teardown,
) -> None:
    data = {
        "result": json.dumps(sds_data),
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
    create_file,
    db: Session,
    teardown,
) -> None:
    data = {
        "result": "this is not json dumps string",
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/files/{create_file.uuid}/cloud-functions",  # noqa
        data=data,
    )

    assert r.status_code == 400
