from fastapi.testclient import TestClient
from fastapi import status

from app.core.config import settings


def test_get_companies(
    client: TestClient,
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
