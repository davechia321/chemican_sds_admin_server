import re
from datetime import datetime

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud
from app.constant.enum import RoleId
from app.core.config import settings
from app.tests.constant.regex import pattern_uuid
from app.tests.constant.seed import (
    customer_company_user_department,
    customer_company_user_phone,
    customer_company_user_position,
)
from app.tests.utils.utils import random_email, random_lower_string


def test_signup_success(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "11AAaa!!",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)
    created_company = r.json()

    assert 200 == r.status_code

    assert (
        re.search(
            r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
            created_company["uuid"],
        )
        is not None
    )
    assert re.search(r"cus_[0-9a-zA-Z]{13}", created_company["customer_id"]) is not None
    assert created_company["name"] == company_name
    assert created_company["subscription_id"] == ""
    assert created_company["next_paid_at"] is None
    assert created_company["deleted_at"] is None
    assert len(created_company["users"]) == 1

    for user in created_company["users"]:
        assert re.search(pattern_uuid, user["company_id"],) is not None
        assert user["email"] == email
        assert user["first_name"] == username
        assert user["last_name"] == username
        assert user["middle_name"] == username
        assert user["is_active"] is False
        assert user["role_id"] == RoleId.DEFAULT
        assert user["deleted_at"] is None
        assert user["phone"] == customer_company_user_phone
        assert user["position"] == customer_company_user_position
        assert user["department"] == customer_company_user_department

    user = crud.user.get_by_email(db, email=email)


def test_signup_fail_password_lack_of_lowercase(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "11AAAA!!",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)

    assert r.status_code == 422


def test_signup_fail_password_lack_of_uppercase(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "11aaaa!!",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)

    assert r.status_code == 422


def test_signup_fail_password_lack_of_number(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "AAAaaa!!",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)

    assert r.status_code == 422


def test_signup_fail_password_lack_of_symbol(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "1111AAaa",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)

    assert r.status_code == 422


def test_signup_fail_password_with_invalid_symbol(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "11AAaa≦≦",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)

    assert r.status_code == 422


def test_signup_fail_password_with_shorter_length(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "11AAaa!",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)

    assert r.status_code == 422


def test_signup_fail_create_stripe_account(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_fail,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    email = random_email()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": "11AAaa!!",
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/signup", json=data)
    response = r.json()

    assert 400 == r.status_code


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_activation_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_deactivate_user,
    mock_stripe_customer_create_success,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    data = {
        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE2NjI5MjY0MDAsIm5iZiI6MTY2Mjg0MDAwMCwic3ViIjoiZjRjMTlmZmMtN2YzYS00NTk0LThjODYtZDYyZTcxZmE2YjNjIn0.DnRa_EhPDWkZQAkVH8IIDDZYkoqiT6Tk9Q0b7CbauDU", # noqa
    }
    r = client.put(f"{settings.API_SERVER_PATH_PREFIX}/signup/activation", json=data)

    assert r.status_code == 200

    user = crud.user.get_by_email(db, email=create_deactivate_user.email)
    assert user.is_active is True


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_activation_fail_with_token_generated_by_invalid_secret_key(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_deactivate_user,
    mock_stripe_customer_create_success,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    data = {
        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE2NjI5MjY0MDAsIm5iZiI6MTY2Mjg0MDAwMCwic3ViIjoiZjRjMTlmZmMtN2YzYS00NTk0LThjODYtZDYyZTcxZmE2YjNjIn0.DnRa_EhPDWkZQAkVH8IIDDZYkoqiT6Tk9Q0b7CbbkDU", # noqa
    }
    r = client.put(f"{settings.API_SERVER_PATH_PREFIX}/signup/activation", json=data)

    assert r.status_code == 400

    user = crud.user.get_by_email(db, email=create_deactivate_user.email)
    assert user.is_active is False


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_activation_fail_token_is_expired(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_deactivate_user,
    mock_stripe_customer_create_success,
    mock_slack_notification,
    mock_send_email,
    db: Session,
    teardown,
) -> None:
    data = {
        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE2NjI4MzY0MDAsIm5iZiI6MTY2Mjg0MDAwMCwic3ViIjoiZjRjMTlmZmMtN2YzYS00NTk0LThjODYtZDYyZTcxZmE2YjNjIn0.4EAmq04ZO5iGaqK9ItHPzg5dig9Cvpwp2NtAe2vcGFs", # noqa
    }
    r = client.put(f"{settings.API_SERVER_PATH_PREFIX}/signup/activation", json=data)

    assert r.status_code == 400

    user = crud.user.get_by_email(db, email=create_deactivate_user.email)
    assert user.is_active is False
