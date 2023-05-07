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
        f"{settings.API_SERVER_PATH_PREFIX}/utils/get-client-ip",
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
    normal_user_token_headers[
        "X-Forwarded-For"
    ] = "2a01:cb04:02f1:1100:b873:1860:ca14:5c9c"
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/utils/get-client-ip",
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200

    response = r.json()

    assert response["ip_address"] == normal_user_token_headers["X-Forwarded-For"]


def test_get_client_ip_fail_with_invalid_ip(
    client: TestClient,
    teardown_before_test,
    normal_user_token_headers,
    teardown,
) -> None:
    normal_user_token_headers["X-Forwarded-For"] = "invalid"
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/utils/get-client-ip",
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200

    response = r.json()

    assert response["ip_address"] == ""
