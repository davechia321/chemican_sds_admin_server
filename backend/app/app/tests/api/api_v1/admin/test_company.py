from datetime import datetime, timezone, timedelta
import base64
import re

from app import crud
from app.constant.enum import PlanId, RoleId
from app.core.config import settings
from app.models.company import Company
from app.models.user import User
from app.models.sds import Sds
from app.tests.constant.seed import (customer_company_other_user_department,
                                     customer_company_other_user_phone,
                                     customer_company_other_user_position)
from app.tests.utils.utils import random_email, random_lower_string
from app import crud

import pytest
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


def test_get_companies(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_superuser,
    superuser_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies",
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
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies",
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
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies",
        headers=assistant_user_token_headers,
    )
    response = r.json()
    assert r.status_code == status.HTTP_200_OK
    assert len(response) == 2

    for company in response:
        assert company["name"] == "株式会社Before Test"


def test_get_admin_company_sds_data_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_superuser,
    superuser_token_headers,
    mock_get_signed_url_success,
    mock_get_file_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}/sdses/{create_sds_assort.uuid}/pdf",  # noqa
        headers=superuser_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert f"b'{response['data']}'" == f"{base64.b64encode(b'success')}"


def test_get_admin_company_sds_data_success_as_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    mock_get_signed_url_success,
    mock_get_file_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}/sdses/{create_sds_assort.uuid}/pdf",  # noqa
        headers=assistant_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert f"b'{response['data']}'" == f"{base64.b64encode(b'success')}"


def test_get_admin_company_sds_data_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    mock_get_signed_url_success,
    mock_get_file_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}/sdses/{create_sds_assort.uuid}/pdf",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 403


def test_create_company_with_user_success(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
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
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=superuser_token_headers,
    )

    assert r.status_code == 200
    res = r.json()

    company = crud.company.get_by_uuid(db=db, uuid=res["company"]["uuid"])
    if company is None:
        assert False
    assert company.name == company_name
    assert company.subscription_id == ""
    assert company.next_paid_at is None
    assert company.subscribed_at is not None
    assert company.renewed_at is not None

    user = crud.user.get_by_email(db=db, email=email)
    if user is None:
        assert False
    assert user.email == email
    assert user.first_name == username
    assert user.last_name == username
    assert user.middle_name == username
    assert user.role_id == RoleId.DEFAULT
    assert user.department == customer_company_other_user_department
    assert user.position == customer_company_other_user_position
    assert user.phone == customer_company_other_user_phone
    assert user.is_active is True


def test_create_company_with_user_success_without_renewed_at(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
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
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": None,
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=superuser_token_headers,
    )

    assert r.status_code == 200
    res = r.json()

    company = crud.company.get_by_uuid(db=db, uuid=res["company"]["uuid"])
    if company is None:
        assert False
    assert company.name == company_name
    assert company.subscription_id == ""
    assert company.next_paid_at is None
    assert company.subscribed_at is not None
    assert company.renewed_at is None

    user = crud.user.get_by_email(db=db, email=email)
    if user is None:
        assert False
    assert user.email == email
    assert user.first_name == username
    assert user.last_name == username
    assert user.middle_name == username
    assert user.role_id == RoleId.DEFAULT
    assert user.department == customer_company_other_user_department
    assert user.position == customer_company_other_user_position
    assert user.phone == customer_company_other_user_phone
    assert user.is_active is True


def test_create_company_with_user_success_without_subscribed_at(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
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
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": None,
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=superuser_token_headers,
    )

    assert r.status_code == 200
    res = r.json()

    company = crud.company.get_by_uuid(db=db, uuid=res["company"]["uuid"])
    if company is None:
        assert False
    assert company.name == company_name
    assert company.subscription_id == ""
    assert company.next_paid_at is None
    assert company.subscribed_at is None
    assert company.renewed_at is not None

    user = crud.user.get_by_email(db=db, email=email)
    if user is None:
        assert False
    assert user.email == email
    assert user.first_name == username
    assert user.last_name == username
    assert user.middle_name == username
    assert user.role_id == RoleId.DEFAULT
    assert user.department == customer_company_other_user_department
    assert user.position == customer_company_other_user_position
    assert user.phone == customer_company_other_user_phone
    assert user.is_active is True


def test_create_company_with_user_fail_without_lowercase(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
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
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=superuser_token_headers,
    )

    assert r.status_code == 422


def test_create_company_with_user_fail_without_uppercase(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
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
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=superuser_token_headers,
    )

    assert r.status_code == 422
    

def test_create_company_with_user_fail_without_number(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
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
        "password": "AAAAaa!!",
        "company_name": company_name,
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=superuser_token_headers,
    )

    assert r.status_code == 422
    

def test_create_company_with_user_fail_without_symbol(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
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
        "password": "11AAaaaa",
        "company_name": company_name,
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=superuser_token_headers,
    )

    assert r.status_code == 422
    

def test_create_company_with_user_fail_with_invalid_symbol(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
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
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=superuser_token_headers,
    )

    assert r.status_code == 422
    

def test_create_company_with_user_fail_with_shorter_password(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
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
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=superuser_token_headers,
    )

    assert r.status_code == 422


def test_create_company_with_user_fail_with_manager(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_assistant_user,
    manager_user_token_headers,
    mock_slack_notification,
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
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=manager_user_token_headers,
    )

    assert r.status_code == 403


def test_create_company_with_user_fail_with_supervisor(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_assistant_user,
    supervisor_user_token_headers,
    mock_slack_notification,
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
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=supervisor_user_token_headers,
    )

    assert r.status_code == 403


def test_create_company_with_user_fail_with_assistant(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    mock_slack_notification,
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
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=assistant_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_create_company_success(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    companies = crud.company.get_all(db, skip=0, limit=100)
    db.commit()
    assert len(companies) == 1

    JST = timezone(timedelta(hours=+9), 'JST')
    data = {
        "name": "1",
        "plan_id": PlanId.FREE,
        "subscribed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies",
        json=data,
        headers=superuser_token_headers,
    )

    assert 200 == r.status_code

    companies = crud.company.get_all(db, skip=0, limit=100)
    db.commit()
    assert len(companies) == 2


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_create_company_fail_with_manager(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_manager_user,
    manager_user_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    JST = timezone(timedelta(hours=+9), 'JST')
    data = {
        "name": "1",
        "plan_id": PlanId.FREE,
        "subscribed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies",
        json=data,
        headers=manager_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_create_company_fail_with_supervisor(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    JST = timezone(timedelta(hours=+9), 'JST')
    data = {
        "name": "1",
        "plan_id": PlanId.FREE,
        "subscribed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies",
        json=data,
        headers=supervisor_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_create_company_fail_with_assistant(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    JST = timezone(timedelta(hours=+9), 'JST')
    data = {
        "name": "1",
        "plan_id": PlanId.FREE,
        "subscribed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies",
        json=data,
        headers=assistant_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
def test_update_company_success(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    JST = timezone(timedelta(hours=+9), 'JST')
    data = {
        "name": "1",
        "plan_id": PlanId.ENTERPRISE,
        "subscribed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}",
        json=data,
        headers=superuser_token_headers,
    )

    assert 200 == r.status_code

    company = crud.company.get_by_uuid(db, uuid=create_company.uuid)
    if company is None:
        raise Exception("company not found")
    db.commit()
    assert company.name == "1"
    assert company.plan_id == PlanId.ENTERPRISE
    assert company.subscribed_at.timestamp() == datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc).timestamp()
    assert company.renewed_at.timestamp() == datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc).timestamp()


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_update_company_fail_with_manager(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_manager_user,
    manager_user_token_headers,
    create_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    JST = timezone(timedelta(hours=+9), 'JST')
    data = {
        "name": "1",
        "plan_id": PlanId.ENTERPRISE,
        "subscribed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}",
        json=data,
        headers=manager_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_update_company_fail_with_supervisor(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    create_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    JST = timezone(timedelta(hours=+9), 'JST')
    data = {
        "name": "1",
        "plan_id": PlanId.ENTERPRISE,
        "subscribed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}",
        json=data,
        headers=supervisor_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_update_company_fail_with_assistant(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    create_company,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    JST = timezone(timedelta(hours=+9), 'JST')
    data = {
        "name": "1",
        "plan_id": PlanId.ENTERPRISE,
        "subscribed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}",
        json=data,
        headers=assistant_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_delete_company_success(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_company,
    create_user,
    create_sds_completed,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}",
        headers=superuser_token_headers,
    )

    assert 200 == r.status_code

    company = crud.company.get_by_uuid(db, uuid=create_company.uuid)
    assert company is None
    db.commit()

    company = db.query(Company).filter(Company.uuid == create_company.uuid).first()
    assert company.deleted_at is not None
    users = db.query(User).filter(User.company_id == create_company.uuid).all()
    assert len(users) == 1
    for user in users:
        assert user.deleted_at is not None
    sdses = db.query(Sds).filter(Sds.company_id == create_company.uuid).all()
    assert len(sdses) == 1
    for sds in sdses:
        assert sds.deleted_at is not None
    db.commit()


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_delete_company_fail_with_manager(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_manager_user,
    manager_user_token_headers,
    create_company,
    create_user,
    create_sds_completed,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}",
        headers=manager_user_token_headers,
    )

    assert r.status_code == 403

    company = db.query(Company).filter(Company.uuid == create_company.uuid).first()
    assert company.deleted_at is None
    users = db.query(User).filter(User.company_id == create_company.uuid).all()
    assert len(users) == 1
    for user in users:
        assert user.deleted_at is None
    sdses = db.query(Sds).filter(Sds.company_id == create_company.uuid).all()
    assert len(sdses) == 1
    for sds in sdses:
        assert sds.deleted_at is None
    db.commit()


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_delete_company_fail_with_supervisor(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_supervisor_user,
    supervisor_user_token_headers,
    create_company,
    create_user,
    create_sds_completed,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}",
        headers=supervisor_user_token_headers,
    )

    assert r.status_code == 403

    company = db.query(Company).filter(Company.uuid == create_company.uuid).first()
    assert company.deleted_at is None
    users = db.query(User).filter(User.company_id == create_company.uuid).all()
    assert len(users) == 1
    for user in users:
        assert user.deleted_at is None
    sdses = db.query(Sds).filter(Sds.company_id == create_company.uuid).all()
    assert len(sdses) == 1
    for sds in sdses:
        assert sds.deleted_at is None
    db.commit()

@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_delete_company_fail_with_assistant(
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    create_company,
    create_user,
    create_sds_completed,
    create_admin_user,
    superuser_token_headers,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}",
        headers=assistant_user_token_headers,
    )

    assert r.status_code == 403

    company = db.query(Company).filter(Company.uuid == create_company.uuid).first()
    assert company.deleted_at is None
    users = db.query(User).filter(User.company_id == create_company.uuid).all()
    assert len(users) == 1
    for user in users:
        assert user.deleted_at is None
    sdses = db.query(Sds).filter(Sds.company_id == create_company.uuid).all()
    assert len(sdses) == 1
    for sds in sdses:
        assert sds.deleted_at is None
    db.commit()


def test_count_companies(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_companies,
    create_superuser,
    superuser_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/count",
        headers=superuser_token_headers,
    )
    assert r.status_code == status.HTTP_200_OK
    response = r.json()
    assert response["total"] == 12
