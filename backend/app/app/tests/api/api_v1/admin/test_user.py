from datetime import datetime

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud
from app.constant.enum import RoleId
from app.core.config import settings


def test_admin_get_users_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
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
            "name": "テスト太郎",
            "company_id": create_admin_company.uuid,
            "role_id": RoleId.ASSISTANT,
        },
    )
    assert r.status_code == 403


def test_admin_create_user_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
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
            "name": "テスト太郎",
            "company_id": create_admin_company.uuid,
            "role_id": RoleId.ASSISTANT,
        },
    )
    assert r.status_code == 403


def test_admin_create_user_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users",  # noqa
        headers=superuser_token_headers,
        json={
            "name": "テスト太郎",
            "email": "f-oda+fromadmin@good-mgr.com",
            "company_id": create_admin_company.uuid,
            "role_id": RoleId.ASSISTANT,
        },
    )
    assert r.status_code == 200
    user = crud.user.get_by_email(db, email="f-oda+fromadmin@good-mgr.com")

    assert user is not None
    assert user.company_id == create_admin_company.uuid
    assert user.name == "テスト太郎"
    assert user.email == "f-oda+fromadmin@good-mgr.com"
    assert user.role_id == RoleId.ASSISTANT
    assert user.deleted_at is None


def test_admin_update_user_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    create_admin_company,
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
            "name": "テスト太郎",
            "company_id": create_admin_company.uuid,
            "role_id": int(RoleId.ASSISTANT),
        },
    )
    assert r.status_code == 403


def test_admin_update_user_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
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
            "name": "テスト太郎",
            "company_id": create_admin_company.uuid,
            "role_id": RoleId.ASSISTANT,
        },
    )
    assert r.status_code == 403


def test_admin_update_user_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_admin_company,
    create_admin_user,
    create_assistant_user2,
    superuser_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "name": "テスト更新太郎",
        "email": "f-oda+update@good-mgr.com",
        "company_id": create_company.uuid,
        "role_id": RoleId.ADMIN,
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
    assert user.name == data["name"]
    assert user.email == data["email"]
    assert user.role_id == data["role_id"]
    assert user.deleted_at is None


def test_admin_delete_user_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_assistant_user,
    create_assistant_user2,
    create_company,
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

