from typing import Dict

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud
from app.constant.enum import RoleId
from app.core.config import settings
from app.tests.constant.seed import (
    customer_company_user_department,
    customer_company_user_email,
    customer_company_user_phone,
    customer_company_user_position,
)
from app.tests.utils.utils import random_email, random_lower_string


def test_get_users_superuser_me(
    client: TestClient,
    teardown_before_test,
    create_superuser,
    superuser_token_headers: Dict[str, str],
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/users/me", headers=superuser_token_headers
    )
    current_user = r.json()
    assert current_user
    assert current_user["is_active"] is True
    assert current_user["role_id"] == RoleId.ADMIN
    assert current_user["email"] == settings.FIRST_SUPERUSER


def test_get_users_normal_user_me(
    client: TestClient,
    teardown_before_test,
    create_superuser,
    normal_user_token_headers: Dict[str, str],
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/users/me", headers=normal_user_token_headers
    )
    current_user = r.json()
    assert current_user
    assert current_user["is_active"] is True
    assert current_user["role_id"] == RoleId.DEFAULT
    assert current_user["email"] == customer_company_user_email


def test_create_user_new_email(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_superuser,
    superuser_token_headers: dict,
    db: Session,
    teardown,
) -> None:
    username = random_email()
    password = random_lower_string()
    data = {
        "first_name": "緑谷出久",
        "last_name": "緑谷出久",
        "middle_name": "緑谷出久",
        "email": username,
        "password": password,
        "company_id": create_company.uuid,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/users/",
        headers=superuser_token_headers,
        json=data,
    )
    assert 200 <= r.status_code < 300
    created_user = r.json()
    user = crud.user.get_by_email(db, email=username)
    assert user
    assert user.email == created_user["email"]
    assert user.role_id == RoleId.DEFAULT


def test_get_existing_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_superuser,
    superuser_token_headers: dict,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/users/{create_user.uuid}",
        headers=superuser_token_headers,
    )
    assert 200 <= r.status_code < 300
    api_user = r.json()
    existing_user = crud.user.get_by_email(db, email=create_user.email)
    assert existing_user
    assert existing_user.email == api_user["email"]


def test_create_user_existing_username(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_superuser,
    superuser_token_headers: dict,
    db: Session,
    teardown,
) -> None:
    data = {
        "first_name": "麗日お茶子",
        "last_name": "麗日お茶子",
        "middle_name": "麗日お茶子",
        "company_id": create_user.company_id,
        "email": create_user.email,
        "password": "password",
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/users/",
        headers=superuser_token_headers,
        json=data,
    )
    created_user = r.json()
    assert r.status_code == 400
    assert "_id" not in created_user


def test_create_user_by_normal_user(
    client: TestClient,
    teardown_before_test,
    normal_user_token_headers: Dict[str, str],
    teardown,
) -> None:
    username = random_email()
    password = random_lower_string()
    data = {"email": username, "password": password}
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/users/",
        headers=normal_user_token_headers,
        json=data,
    )
    assert r.status_code == 400
