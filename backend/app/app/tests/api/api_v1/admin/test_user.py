from datetime import datetime

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud
from app.constant.enum import RoleId
from app.core.config import settings
from app.tests.constant.seed import (
    assistant_user_department,
    assistant_user_phone,
    assistant_user_position,
    super_user_department,
    super_user_phone,
    super_user_position,
)


def test_admin_get_users_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_departments,
    create_user,
    normal_user_token_headers,
    create_admin_company,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users?limit=50&page=0",  # noqa
        headers=normal_user_token_headers,
    )
    assert r.status_code == 403


def test_admin_get_users_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_admin_departments,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users?limit=50&page=0",  # noqa
        headers=assistant_user_token_headers,
    )
    assert r.status_code == 403


def test_admin_get_users_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_admin_departments,
    create_admin_user,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users?limit=50&page=0",  # noqa
        headers=superuser_token_headers,
    )
    assert r.status_code == 200


def test_admin_create_user_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_departments,
    create_user,
    normal_user_token_headers,
    create_admin_company,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users",  # noqa
        headers=normal_user_token_headers,
        json={
            "email": "f-oda+fromassistant@good-mgr.com",
            "password": "11AAaa!!",
            "first_name": "テスト太郎",
            "last_name": "テスト太郎",
            "middle_name": "テスト太郎",
            "company_id": create_admin_company.uuid,
            "role_id": RoleId.ASSISTANT,
            "department": assistant_user_department,
            "position": assistant_user_position,
            "phone": assistant_user_phone,
        },
    )
    assert r.status_code == 403


def test_admin_create_user_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_admin_departments,
    create_assistant_user,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users",  # noqa
        headers=assistant_user_token_headers,
        json={
            "email": "f-oda+fromassistant@good-mgr.com",
            "password": "11AAaa!!",
            "first_name": "テスト太郎",
            "last_name": "テスト太郎",
            "middle_name": "テスト太郎",
            "company_id": create_admin_company.uuid,
            "role_id": RoleId.ASSISTANT,
            "position": assistant_user_position,
            "phone": assistant_user_phone,
        },
    )
    assert r.status_code == 403


def test_admin_create_user_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_admin_departments,
    create_admin_user,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users",  # noqa
        headers=superuser_token_headers,
        json={
            "first_name": "テスト",
            "password": "11AAaa!!",
            "last_name": "太郎",
            "middle_name": "ジョナサン",
            "email": "f-oda+fromadmin@good-mgr.com",
            "company_id": create_admin_company.uuid,
            "departments": [create_admin_departments[0].uuid],
            "role_id": RoleId.ASSISTANT,
            "position": super_user_position,
            "phone": super_user_phone,
        },
    )
    assert r.status_code == 200
    user = crud.user.get_by_email(db, email="f-oda+fromadmin@good-mgr.com")

    assert user is not None
    assert user.company_id == create_admin_company.uuid
    assert user.first_name == "テスト"
    assert user.last_name == "太郎"
    assert user.middle_name == "ジョナサン"
    assert user.email == "f-oda+fromadmin@good-mgr.com"
    assert user.role_id == RoleId.ASSISTANT
    assert user.deleted_at is None
    # TODO: 正規化完了後に削除
    assert user.department == ""
    assert user.departments[0].uuid == create_admin_departments[0].uuid
    assert user.departments[0].name == create_admin_departments[0].name
    assert user.position == super_user_position
    assert user.phone == super_user_phone
    assert user.is_active is True


def test_admin_update_user_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_departments,
    create_user,
    normal_user_token_headers,
    create_admin_company,
    create_admin_departments,
    create_assistant_user,
    create_assistant_user2,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users/{create_assistant_user2.uuid}",  # noqa
        headers=normal_user_token_headers,
        json={
            "email": "f-oda+update@good-mgr.com",
            "first_name": "テスト太郎",
            "last_name": "テスト太郎",
            "middle_name": "テスト太郎",
            "company_id": create_admin_company.uuid,
            "departments": [create_admin_departments[1].uuid],
            "role_id": int(RoleId.ASSISTANT),
            "position": super_user_position,
            "phone": super_user_phone,
        },
    )
    assert r.status_code == 403


def test_admin_update_user_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_admin_departments,
    create_assistant_user,
    create_assistant_user2,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users/{create_assistant_user2.uuid}",  # noqa
        headers=assistant_user_token_headers,
        json={
            "email": "f-oda+update@good-mgr.com",
            "first_name": "テスト太郎",
            "last_name": "テスト太郎",
            "middle_name": "テスト太郎",
            "company_id": create_admin_company.uuid,
            "role_id": RoleId.ASSISTANT,
            "position": super_user_position,
            "phone": super_user_phone,
        },
    )
    assert r.status_code == 403


def test_admin_update_user_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_admin_company,
    create_admin_departments,
    create_admin_user,
    create_assistant_user2,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "first_name": "テスト",
        "last_name": "更新",
        "middle_name": "太郎",
        "email": "f-oda+update@good-mgr.com",
        "company_id": create_company.uuid,
        "departments": [create_admin_departments[1].uuid],
        "role_id": RoleId.ADMIN,
        "position": super_user_position,
        "phone": super_user_phone,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users/{create_assistant_user2.uuid}",  # noqa
        json=data,
        headers=superuser_token_headers,
    )
    assert r.status_code == 200
    user = crud.user.get_by_uuid(db, uuid=create_assistant_user2.uuid)

    assert user is not None
    assert user.company_id == data["company_id"]
    assert user.first_name == data["first_name"]
    assert user.last_name == data["last_name"]
    assert user.middle_name == data["middle_name"]
    assert user.email == data["email"]
    assert user.role_id == data["role_id"]
    assert user.deleted_at is None
    # TODO: 正規化完了後に削除
    assert user.department == ""
    assert user.departments[0].uuid == create_admin_departments[1].uuid
    assert user.departments[0].name == create_admin_departments[1].name
    assert user.position == super_user_position
    assert user.phone == super_user_phone


def test_admin_delete_user_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_admin_departments,
    create_assistant_user,
    create_assistant_user2,
    create_company,
    create_departments,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users/{create_assistant_user2.uuid}",  # noqa
        headers=normal_user_token_headers,
    )
    assert r.status_code == 403


def test_admin_delete_user_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_admin_departments,
    create_assistant_user,
    create_assistant_user2,
    assistant_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users/{create_assistant_user2.uuid}",  # noqa
        headers=assistant_user_token_headers,
    )
    assert r.status_code == 403


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_admin_delete_user_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_admin_departments,
    create_admin_user,
    create_assistant_user,
    create_assistant_user2,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users/{create_assistant_user2.uuid}",  # noqa
        headers=superuser_token_headers,
    )
    assert r.status_code == 200

    user = crud.user.get_by_uuid(db, uuid=create_assistant_user2.uuid)
    assert user is None
