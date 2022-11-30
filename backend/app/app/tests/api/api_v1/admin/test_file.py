from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.core.config import settings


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
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files/?limit=15&page=0&status_id_list=1000",  # noqa
        headers=superuser_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["files"]) == 15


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
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files/?limit=50&page=0&status_id_list=1000",  # noqa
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
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files/?limit=15&page=3&status_id_list=1000",  # noqa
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
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files/?limit=15&page=0&status_id_list=1000",  # noqa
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
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files/?limit=15&page=0&status_id_list=1000",  # noqa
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
        f"{settings.API_SERVER_PATH_PREFIX}/admin/files/?limit=50&page=0&status_id_list=1000",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    # ASSISTANTは15個だけしか見えない
    assert r.status_code == 200
    assert len(response["files"]) == 15
