import base64
import re

from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.constant.enum import PlanId, RoleId
from app.core.config import settings
from app.tests.constant.seed import (
    customer_company_other_user_department,
    customer_company_other_user_phone,
    customer_company_other_user_position,
)
from app.tests.utils.utils import random_email, random_lower_string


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
        assert company["name"] == ""


def test_get_admin_company_sds_data_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_superuser,
    superuser_token_headers,
    mock_get_signed_url_success,
    mock_get_file_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}/sdses/{create_sds_analisys_completed.uuid}/pdf",  # noqa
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
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    assistant_user_token_headers,
    mock_get_signed_url_success,
    mock_get_file_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}/sdses/{create_sds_analisys_completed.uuid}/pdf",  # noqa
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
    create_sds_analisys_completed,
    normal_user_token_headers,
    mock_get_signed_url_success,
    mock_get_file_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}/sdses/{create_sds_analisys_completed.uuid}/pdf",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 403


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
    email = random_email()
    password = random_lower_string()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": password,
        "company_name": company_name,
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies",
        json=data,
        headers=superuser_token_headers,
    )

    assert 200 == r.status_code
    res = r.json()

    assert (
        re.search(
            r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
            res["company"]["uuid"],
        )
        is not None
    )
    assert re.search(r"cus_[0-9a-zA-Z]{13}", res["company"]["customer_id"]) is not None
    assert res["company"]["name"] == company_name
    assert res["company"]["subscription_id"] == ""
    assert res["company"]["subscribed_at"] is None
    assert res["company"]["next_paid_at"] is None
    assert res["company"]["renewed_at"] is None
    assert len(res["company"]["users"]) == 1

    for user in res["company"]["users"]:
        assert user["email"] == email
        assert user["first_name"] == username
        assert user["last_name"] == username
        assert user["middle_name"] == username
        assert user["role_id"] == RoleId.DEFAULT
        assert user["department"] == customer_company_other_user_department
        assert user["position"] == customer_company_other_user_position
        assert user["phone"] == customer_company_other_user_phone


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
    email = random_email()
    password = random_lower_string()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": password,
        "company_name": company_name,
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies",
        json=data,
        headers=supervisor_user_token_headers,
    )

    assert r.status_code == 403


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
    email = random_email()
    password = random_lower_string()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": password,
        "company_name": company_name,
        "plan_id": PlanId.FREE,
        "department": customer_company_other_user_department,
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies",
        json=data,
        headers=assistant_user_token_headers,
    )

    assert r.status_code == 403
