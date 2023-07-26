from typing import Dict

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud
from app.constant.enum import RoleId
from app.core.config import settings
from app.tests.constant.seed import customer_company_user_email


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
    normal_user_token_headers,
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
