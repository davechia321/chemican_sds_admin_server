import datetime
import os
import time
from typing import Dict

from app import crud
from app.core.config import settings
from app.models.user import User
from fastapi.testclient import TestClient
from jose import jwt
from sqlalchemy.orm import Session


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


def test_activation_remind_email_success_with_unactivated_user(
    client: TestClient,
    db: Session,
    teardown_before_test,
    create_halfways_unactivated_user,
    mock_send_email,
    teardown,
) -> None:
    access_payload = {
        "token_type": "access_token",
        "project": os.environ["PROJECT_NAME"], 
    }
    access_token = jwt.encode(
        access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
    )

    response = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/activation/reminder",
        headers={"Authorization": f"Bearer {access_token}"}
    )

    assert response.status_code == 200
    assert response.json()["data"] == "1件のメールを送信しました"


def test_activation_remind_email_fail_with_not_authrize(
    client: TestClient,
    db: Session,
    teardown_before_test,
    create_halfways_unactivated_user,
    teardown,
) -> None:
    access_payload = {
        "token_type": "access_token",
        "project": "INVALID_PROJECT_NAME",
    }
    access_token = jwt.encode(
        access_payload, "INVALID_SECRET", algorithm="HS256"
    )

    response = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/activation/reminder",
        headers={"Authorization": f"Bearer {access_token}"}
    )

    assert response.status_code == 401
    assert response.json()["data"] == "トークン不一致です"


def test_delete_expired_unactivated_users_success(
    client: TestClient,
    db: Session,
    teardown_before_test,
    create_expired_unactivated_user,
    create_manager_user,
    mock_send_email,
    #teardown,
) -> None:
    access_payload = {
        "token_type": "access_token",
        "project": os.environ["PROJECT_NAME"], 
    }
    access_token = jwt.encode(
        access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
    )

    response = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/delete/expired_unactivated_users",
        headers={"Authorization": f"Bearer {access_token}"}
    )

    assert response.status_code == 200
    assert response.json()["data"] == "1件のユーザーを削除しました"

    users = crud.user.get_all(db=db)
    assert len(users) == 1


def test_delete_expired_unactivated_users_fail_with_not_authrize(
    client: TestClient,
    db: Session,
    teardown_before_test,
    create_expired_unactivated_user,
    create_manager_user,
    mock_send_email,
    teardown,
) -> None:
    access_payload = {
        "token_type": "access_token",
        "project": "INVALID_PROJECT_NAME",
    }
    access_token = jwt.encode(
        access_payload, "INVALID_SECRET", algorithm="HS256"
    )

    response = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/delete/expired_unactivated_users",
        headers={"Authorization": f"Bearer {access_token}"}
    )

    assert response.status_code == 401
    assert response.json()["data"] == "トークン不一致です"