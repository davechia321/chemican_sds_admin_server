from fastapi.testclient import TestClient

from app.core.config import settings


def test_get_access_token_success(
    client: TestClient,teardown_before_test, create_superuser, teardown
) -> None:
    login_data = {
        "username": settings.FIRST_SUPERUSER,
        "password": settings.FIRST_SUPERUSER_PASSWORD,
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )
    tokens = r.json()
    assert r.status_code == 200
    assert "access_token" in tokens
    assert tokens["access_token"]


def test_login_superuser_fail_with_wrong_username(
    client: TestClient,teardown_before_test, create_superuser, teardown
) -> None:
    login_data = {
        "username": "wrong_user@google.com",
        "password": settings.FIRST_SUPERUSER_PASSWORD,
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )
    assert r.status_code == 400


def test_login_superuser_fail_with_wrong_password(
    client: TestClient,teardown_before_test, create_superuser, teardown
) -> None:
    login_data = {
        "username": settings.FIRST_SUPERUSER,
        "password": "wrongpassword",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )
    assert r.status_code == 400


def test_get_access_token_fail_with_normal_user(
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
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )
    assert r.status_code == 403


def test_login_as_assistant_success(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_assistant_user,
    teardown,
) -> None:
    login_data = {
        "username": create_assistant_user.email,
        "password": "password",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )
    tokens = r.json()
    assert r.status_code == 200
    assert "access_token" in tokens
    assert tokens["access_token"]


def test_login_as_supervisor_success(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_supervisor_user,
    teardown,
) -> None:
    login_data = {
        "username": create_supervisor_user.email,
        "password": "password",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )
    tokens = r.json()
    assert r.status_code == 200
    assert "access_token" in tokens
    assert tokens["access_token"]


def test_login_as_manager_success(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_manager_user,
    teardown,
) -> None:
    login_data = {
        "username": create_manager_user.email,
        "password": "password",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )
    tokens = r.json()
    assert r.status_code == 200
    assert "access_token" in tokens
    assert tokens["access_token"]


def test_login_as_assistant_fail_with_wrong_user_name(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_assistant_user,
    teardown,
) -> None:
    login_data = {
        "username": "wrongemail",
        "password": "password",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )
    assert r.status_code == 400


def test_login_as_assistant_fail_with_wrong_password(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_assistant_user,
    teardown,
) -> None:
    login_data = {
        "username": create_assistant_user.email,
        "password": "wrongpassword",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )
    assert r.status_code == 400


def test_login_as_assistant_fail_with_deactivated(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_deactivated_assistant_user,
    teardown,
) -> None:
    login_data = {
        "username": create_deactivated_assistant_user.email,
        "password": "password",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )

    assert r.status_code == 400


def test_login_as_supervisor_fail_with_deactivated(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_deactivated_supervisor_user,
    teardown,
) -> None:
    login_data = {
        "username": create_deactivated_supervisor_user.email,
        "password": "password",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )

    assert r.status_code == 400


def test_login_as_manager_fail_with_deactivated(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_deactivated_manager_user,
    teardown,
) -> None:
    login_data = {
        "username": create_deactivated_manager_user.email,
        "password": "password",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )

    assert r.status_code == 400