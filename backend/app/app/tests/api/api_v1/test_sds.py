import json

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.crud import crud_sds
from app.core.config import settings
from app.tests.constant.sds import sds_data


def test_update_sds_success(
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
        f"{settings.API_SERVER_PATH_PREFIX}/sds/{create_file.sds.uuid}/data",  # noqa
        data=data,
    )
    updated_sds = crud_sds.sds.get_sds(db=db, uuid=create_file.sds.uuid)

    assert r.status_code == 200
    assert updated_sds.uuid == create_file.sds.uuid
    assert updated_sds.company_id == create_file.sds.company_id
    assert updated_sds.file_id == create_file.sds.file_id
    assert updated_sds.data == sds_data


def test_update_sds_fail_wrong_uuid(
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
        f"{settings.API_SERVER_PATH_PREFIX}/sds/wrong-uuid/data",  # noqa
        data=data,
    )

    assert r.status_code == 400


def test_update_sds_fail_wrong_data_format(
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
        f"{settings.API_SERVER_PATH_PREFIX}/sds/wrong-uuid/data",  # noqa
        data=data,
    )

    assert r.status_code == 400
