from typing import Dict

from app.core.config import settings
from fastapi.testclient import TestClient


def test_get_access_token(client: TestClient, teardown_before_test, create_superuser, teardown) -> None:
    login_data = {
        "username": settings.FIRST_SUPERUSER,
        "password": settings.FIRST_SUPERUSER_PASSWORD,
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/login/access-token", data=login_data
    )
    tokens = r.json()
    assert r.status_code == 200
    assert "access_token" in tokens
    assert tokens["access_token"]


def test_login_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    teardown,
) -> None:
    login_data = {
        "username": create_user.email,
        "password": "password",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/login/access-token", data=login_data
    )

    assert r.status_code == 200


def test_login_fail_with_invalid_username(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    teardown,
) -> None:
    login_data = {
        "username": "invalid_username@good-mgr.com",
        "password": "password",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/login/access-token", data=login_data
    )

    assert r.status_code == 400


def test_login_fail_with_invalid_password(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    teardown,
) -> None:
    login_data = {
        "username": create_user.email,
        "password": "invalidpassword",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/login/access-token", data=login_data
    )

    assert r.status_code == 400


def test_login_success_with_unactivated_recent_user(
    client: TestClient,
    teardown_before_test,
    create_recent_unactivated_user,
    teardown,
) -> None:
    login_data = {
        "username": create_recent_unactivated_user.email,
        "password": "password",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/login/access-token", data=login_data
    )

    assert r.status_code == 200
    assert "access_token" in r.json()


def test_login_fail_with_unactivated_expired_user(
    client: TestClient,
    teardown_before_test,
    create_expired_unactivated_user,
    teardown,
) -> None:
    login_data = {
        "username": create_expired_unactivated_user.email,
        "password": "password",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/login/access-token", data=login_data
    )

    assert r.status_code == 400