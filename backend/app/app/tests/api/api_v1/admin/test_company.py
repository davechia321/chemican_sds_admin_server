import base64

from fastapi.testclient import TestClient
from fastapi import status
from sqlalchemy.orm import Session

from app.core.config import settings


def test_get_companies(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_superuser,
    superuser_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/",
        headers=superuser_token_headers,
    )
    assert r.status_code == status.HTTP_200_OK
    response = r.json()
    assert len(response) == 2


def test_get_companies_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/",
        headers=normal_user_token_headers,
    )
    assert r.status_code == status.HTTP_403_FORBIDDEN


def test_get_companies_as_assistant_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/",
        headers=assistant_user_token_headers,
    )
    response = r.json()
    assert r.status_code == status.HTTP_200_OK
    assert len(response) == 2

    for company in response:
        assert company["name"] == ""


def test_get_admin_company_file_data_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    create_superuser,
    superuser_token_headers,
    mock_get_signed_url_success,
    mock_get_file_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}/files/{create_file_analisys_completed.uuid}",  # noqa
        headers=superuser_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert f"b'{response['data']}'" == f"{base64.b64encode(b'success')}"


def test_get_admin_company_file_data_success_as_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    mock_get_signed_url_success,
    mock_get_file_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}/files/{create_file_analisys_completed.uuid}",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert f"b'{response['data']}'" == f"{base64.b64encode(b'success')}"


def test_get_admin_company_file_data_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    mock_get_signed_url_success,
    mock_get_file_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}/files/{create_file_analisys_completed.uuid}",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 403
