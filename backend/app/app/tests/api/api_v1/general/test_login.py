from typing import Dict

from fastapi.testclient import TestClient

from app.core.config import settings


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


def test_fail_login_with_deactivated_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_deactivate_user,
    teardown,
) -> None:
    login_data = {
        "username": create_deactivate_user.email,
        "password": "password",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/login/access-token", data=login_data
    )

    assert r.status_code == 400


def test_use_access_token(
    client: TestClient, teardown_before_test,
    create_superuser,
    superuser_token_headers: Dict[str, str],
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/login/test-token",
        headers=superuser_token_headers,
    )
    result = r.json()
    assert r.status_code == 200
    assert "email" in result
