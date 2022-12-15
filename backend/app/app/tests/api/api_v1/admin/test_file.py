import datetime

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud, schemas
from app.core.config import settings
from app.constant.enum import StatusId
from app.tests.constant.excel import upload_excel_1, upload_excel_2, upload_excel_3


def test_admin_get_files_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_files_analisys_completed,
    create_superuser,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files?limit=15&page=0&status_id_list=1000",  # noqa
        headers=superuser_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["files"]) == 15


def test_admin_get_files_with_assistant_log_success_with_super_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    create_superuser,
    create_assistant_user,
    create_assistant_log,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files?limit=15&page=0&status_id_list=1000",  # noqa
        headers=superuser_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["files"]) == 1
    for file in response["files"]:
        assert len(file["assistant_logs"]) == 1
        for log in file["assistant_logs"]:
            assert log["user"] is not None
            assert log["user"]["email"] == create_assistant_user.email
            assert log["user"]["name"] == create_assistant_user.name
            assert log["user"]["uuid"] == create_assistant_user.uuid


def test_admin_get_files_with_assistant_log_success_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files?limit=15&page=0&status_id_list=1000",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["files"]) == 1
    for file in response["files"]:
        assert len(file["assistant_logs"]) == 1
        for log in file["assistant_logs"]:
            assert log["user"] is not None
            assert log["user"]["email"] == create_assistant_user.email
            assert log["user"]["name"] == create_assistant_user.name
            assert log["user"]["uuid"] == create_assistant_user.uuid


def test_admin_get_files_success_with_limit(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_files_analisys_completed,
    create_superuser,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files?limit=50&page=0&status_id_list=1000",  # noqa
        headers=superuser_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["files"]) == 50


def test_admin_get_files_success_with_page(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_files_analisys_completed,
    create_superuser,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files?limit=15&page=3&status_id_list=1000",  # noqa
        headers=superuser_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["files"]) == 5


def test_admin_get_files_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_files_analisys_completed,
    create_superuser,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files?limit=15&page=0&status_id_list=1000",  # noqa
        headers=normal_user_token_headers,
    )
    assert r.status_code == 403


def test_admin_get_files_fail_with_success_with_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_files_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files?limit=15&page=0&status_id_list=1000",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["files"]) == 15


def test_admin_get_files_fail_with_success_with_assistant_with_limit(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_files_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files?limit=50&page=0&status_id_list=1000",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    # ASSISTANTは15個だけしか見えない
    assert r.status_code == 200
    assert len(response["files"]) == 15


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_by_excel_success_1(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_files_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        user_id=create_assistant_user.uuid,
        file_id="1",
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    prev_assistant_log = crud.assistant_log.create(db=db, obj_in=assistant_log_in)

    with open("app/tests/files/upload_1.xlsx", "rb") as f:
        r = client.put(
            f"{settings.API_SERVER_PATH_PREFIX}/admin/files/{create_files_analisys_completed[0].uuid}/excel",  # noqa
            files={
                "file": (
                    "upload_1.xlsx",
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            },
            data={
                "status_id": int(StatusId.PROCESSED),
                "assistant_log_id": prev_assistant_log.id,
            },
            headers=assistant_user_token_headers,
        )

    file = crud.file.get_file(db=db, uuid=create_files_analisys_completed[0].uuid)
    if file is None:
        raise Exception

    assert r.status_code == 200
    assert file.uuid == create_files_analisys_completed[0].uuid
    assert file.name == create_files_analisys_completed[0].name
    assert file.timestamp == create_files_analisys_completed[0].timestamp
    assert file.company_id == create_files_analisys_completed[0].company_id
    assert file.user_id == create_files_analisys_completed[0].user_id
    assert file.status_id == StatusId.PROCESSED
    assert file.deleted_at == create_files_analisys_completed[0].deleted_at
    assert file.published_at == datetime.date(2022, 5, 1)
    assert file.revised_at is None
    assert file.note == create_files_analisys_completed[0].note

    assert file.sds.uuid == create_files_analisys_completed[0].sds.uuid
    assert file.sds.company_id == create_files_analisys_completed[0].sds.company_id
    assert file.sds.file_id == create_files_analisys_completed[0].sds.file_id
    assert (
        file.sds.data["section1"]["manufacturer"]
        == upload_excel_1["section1"]["manufacturer"]
    )
    assert (
        file.sds.data["section1"]["importer"] == upload_excel_1["section1"]["importer"]
    )
    assert file.sds.data["section2_ghs"] == upload_excel_1["section2_ghs"]
    for key in upload_excel_1["section2"].keys():
        assert file.sds.data["section2"][key] == upload_excel_1["section2"][key]
    assert file.sds.data["section3"] == upload_excel_1["section3"]
    assert file.sds.data["section9"] == upload_excel_1["section9"]
    assert file.sds.data["section14"] == upload_excel_1["section14"]
    assert file.sds.data == upload_excel_1
    assert file.sds.deleted_at == create_files_analisys_completed[0].sds.deleted_at
    assert file.sds.whole_text == create_files_analisys_completed[0].sds.whole_text


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_by_excel_success_2(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_files_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        user_id=create_assistant_user.uuid,
        file_id="1",
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    prev_assistant_log = crud.assistant_log.create(db=db, obj_in=assistant_log_in)

    with open("app/tests/files/upload_2.xlsx", "rb") as f:
        r = client.put(
            f"{settings.API_SERVER_PATH_PREFIX}/admin/files/{create_files_analisys_completed[0].uuid}/excel",  # noqa
            files={
                "file": (
                    "upload_2.xlsx",
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            },
            data={
                "status_id": int(StatusId.PROCESSED),
                "assistant_log_id": prev_assistant_log.id,
            },
            headers=assistant_user_token_headers,
        )

    file = crud.file.get_file(db=db, uuid=create_files_analisys_completed[0].uuid)
    if file is None:
        raise Exception

    assert r.status_code == 200
    assert file.uuid == create_files_analisys_completed[0].uuid
    assert file.name == create_files_analisys_completed[0].name
    assert file.timestamp == create_files_analisys_completed[0].timestamp
    assert file.company_id == create_files_analisys_completed[0].company_id
    assert file.user_id == create_files_analisys_completed[0].user_id
    assert file.status_id == StatusId.PROCESSED
    assert file.deleted_at == create_files_analisys_completed[0].deleted_at
    assert file.published_at == datetime.date(2022, 1, 31)
    assert file.revised_at == datetime.date(2022, 1, 31)
    assert file.note == create_files_analisys_completed[0].note

    assert file.sds.uuid == create_files_analisys_completed[0].sds.uuid
    assert file.sds.company_id == create_files_analisys_completed[0].sds.company_id
    assert file.sds.file_id == create_files_analisys_completed[0].sds.file_id
    assert (
        file.sds.data["section1"]["manufacturer"]
        == upload_excel_2["section1"]["manufacturer"]
    )
    assert (
        file.sds.data["section1"]["importer"] == upload_excel_2["section1"]["importer"]
    )
    assert file.sds.data["section2_ghs"] == upload_excel_2["section2_ghs"]
    for key in upload_excel_2["section2"].keys():
        assert file.sds.data["section2"][key] == upload_excel_2["section2"][key]
    assert file.sds.data["section3"] == upload_excel_2["section3"]
    assert file.sds.data["section9"] == upload_excel_2["section9"]
    assert file.sds.data["section14"] == upload_excel_2["section14"]
    assert file.sds.deleted_at == create_files_analisys_completed[0].sds.deleted_at
    assert file.sds.whole_text == create_files_analisys_completed[0].sds.whole_text


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_by_excel_success_3(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_files_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        user_id=create_assistant_user.uuid,
        file_id="1",
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    prev_assistant_log = crud.assistant_log.create(db=db, obj_in=assistant_log_in)

    with open("app/tests/files/upload_3.xlsx", "rb") as f:
        r = client.put(
            f"{settings.API_SERVER_PATH_PREFIX}/admin/files/{create_files_analisys_completed[0].uuid}/excel",  # noqa
            files={
                "file": (
                    "upload_3.xlsx",
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            },
            data={
                "status_id": int(StatusId.PROCESSED),
                "assistant_log_id": prev_assistant_log.id,
            },
            headers=assistant_user_token_headers,
        )

    file = crud.file.get_file(db=db, uuid=create_files_analisys_completed[0].uuid)
    if file is None:
        raise Exception

    assert r.status_code == 200
    assert file.uuid == create_files_analisys_completed[0].uuid
    assert file.name == create_files_analisys_completed[0].name
    assert file.timestamp == create_files_analisys_completed[0].timestamp
    assert file.company_id == create_files_analisys_completed[0].company_id
    assert file.user_id == create_files_analisys_completed[0].user_id
    assert file.status_id == StatusId.PROCESSED
    assert file.deleted_at == create_files_analisys_completed[0].deleted_at
    assert file.published_at == datetime.date(2020, 2, 29)
    assert file.revised_at == datetime.date(2024, 2, 29)
    assert file.note == create_files_analisys_completed[0].note

    assert file.sds.uuid == create_files_analisys_completed[0].sds.uuid
    assert file.sds.company_id == create_files_analisys_completed[0].sds.company_id
    assert file.sds.file_id == create_files_analisys_completed[0].sds.file_id
    assert (
        file.sds.data["section1"]["manufacturer"]
        == upload_excel_3["section1"]["manufacturer"]
    )
    assert (
        file.sds.data["section1"]["importer"] == upload_excel_3["section1"]["importer"]
    )
    assert file.sds.data["section2_ghs"] == upload_excel_3["section2_ghs"]
    for key in upload_excel_3["section2"].keys():
        assert file.sds.data["section2"][key] == upload_excel_3["section2"][key]
    assert file.sds.data["section3"] == upload_excel_3["section3"]
    assert file.sds.data["section9"] == upload_excel_3["section9"]
    assert file.sds.data["section14"] == upload_excel_3["section14"]
    assert file.sds.deleted_at == create_files_analisys_completed[0].sds.deleted_at
    assert file.sds.whole_text == create_files_analisys_completed[0].sds.whole_text
