from fastapi.testclient import TestClient
from app.core.config import settings


def test_get_client_ip_from_fastly(
    client: TestClient,
    teardown_before_test,
    normal_user_token_headers,
    teardown,
) -> None:
    normal_user_token_headers["fastly-client-ip"] = "127.0.0.1"
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/utils/get-client-ip/",
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200

    response = r.json()

    assert response["ip_address"] == normal_user_token_headers["fastly-client-ip"]


def test_get_client_ip_from_forwarded_for(
    client: TestClient,
    teardown_before_test,
    normal_user_token_headers,
    teardown,
) -> None:
    normal_user_token_headers["X-Forwarded-For"] = "127.0.0.1"
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/utils/get-client-ip/",
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200

    response = r.json()

    assert response["ip_address"] == normal_user_token_headers["X-Forwarded-For"]
