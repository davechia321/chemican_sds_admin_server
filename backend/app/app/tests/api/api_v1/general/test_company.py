import base64
import datetime
import re

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud
from app.constant.enum import PlanId, RoleId, StatusId
from app.constant.constant import DEFAULT_DATA
from app.core.config import settings
from app.models import File
from app.schemas.company import CompanyUpdate
from app.tests.constant.regex import pattern_customer_id, pattern_uuid
from app.tests.constant.seed import (
    customer_company_file_note,
    customer_company_file_uuid,
    customer_company_other_user_email,
    customer_company_other_user_name,
    customer_company_renewed_at,
    customer_company_subscription_id,
)
from app.tests.utils.utils import random_email, random_lower_string


def test_get_company_user_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/users",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200

    for user in response:
        assert re.search(pattern_uuid, user["company_id"]) is not None
        assert user["email"] == create_user.email
        assert user["name"] == create_user.name
        assert user["deleted_at"] is None
        assert user["is_active"] is True
        assert user["role_id"] == RoleId.DEFAULT


def test_get_company_user_fail_request_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_subscribed_free_other_company,
    create_other_company_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_other_company.uuid}/users",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 403


def test_create_company_with_user_success(
    db: Session,
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_success,
    teardown,
) -> None:
    email = random_email()
    password = random_lower_string()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "name": username,
        "email": email,
        "password": password,
        "company_name": company_name,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/companies/", json=data)
    created_company = r.json()

    assert 200 == r.status_code

    assert re.search(pattern_uuid, created_company["uuid"]) is not None
    assert (
        re.search(
            pattern_customer_id,
            created_company["customer_id"],
        )
        is not None
    )
    assert created_company["name"] == company_name
    assert created_company["phone"] == ""
    assert created_company["next_paid_at"] is None
    assert created_company["renewed_at"] is None
    assert created_company["subscribed_at"] is None
    assert created_company["deleted_at"] is None
    assert created_company["plan_id"] == PlanId.FREE
    assert created_company["subscription_id"] == ""
    assert len(created_company["users"]) == 1

    for user in created_company["users"]:
        assert re.search(pattern_uuid, user["company_id"]) is not None
        assert user["email"] == email
        assert user["name"] == username
        assert user["deleted_at"] is None
        assert user["is_active"] is True
        assert user["role_id"] == RoleId.DEFAULT

    user = crud.user.get_by_email(db, email=email)


def test_create_company_with_user_fail_create_stripe_account(
    db: Session,
    client: TestClient,
    teardown_before_test,
    mock_stripe_customer_create_fail,
    teardown,
) -> None:
    email = random_email()
    password = random_lower_string()
    username = "爆轟克樹"
    company_name = "株式会社Good Moneyger"
    data = {
        "name": username,
        "email": email,
        "password": password,
        "company_name": company_name,
    }
    r = client.post(f"{settings.API_SERVER_PATH_PREFIX}/companies/", json=data)
    response = r.json()

    assert 400 == r.status_code
    assert response["detail"] == "Bad Request"


def test_update_company_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "name": "株式会社ABC",
        "phone": "+81309876543",
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}",  # noqa
        json=data,
        headers=normal_user_token_headers,
    )

    updated_company = crud.company.get_by_uuid(
        db=db,
        uuid=create_company.uuid,
    )
    if updated_company is None:
        raise Exception

    assert r.status_code == 200
    assert updated_company.name == data["name"]
    assert updated_company.phone == data["phone"]
    assert updated_company.customer_id == create_company.customer_id
    assert updated_company.subscription_id == create_company.subscription_id
    assert updated_company.subscribed_at == create_company.subscribed_at
    assert updated_company.next_paid_at == create_company.next_paid_at
    assert updated_company.renewed_at == create_company.renewed_at
    assert updated_company.plan_id == create_company.plan_id
    assert updated_company.deleted_at == create_company.deleted_at


def test_update_company_fail_with_name_empty(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "name": "",
        "phone": "+81309876543",
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}",  # noqa
        json=data,
        headers=normal_user_token_headers,
    )

    assert r.status_code == 422


def test_update_company_fail_with_phone_empty(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "name": "株式会社ABC",
        "phone": "",
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}",  # noqa
        json=data,
        headers=normal_user_token_headers,
    )

    assert r.status_code == 422


def test_update_company_fail_when_other_company_user_request(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_subscribed_free_other_company,
    create_other_company_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "name": "株式会社ABC",
        "phone": "+81309876543",
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_other_company.uuid}",  # noqa
        json=data,
        headers=normal_user_token_headers,
    )

    assert r.status_code == 403


def test_delete_company_user_success(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/users/{create_user.email}",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200

    assert response["email"] == create_user.email
    assert response["company_id"] == create_user.company_id
    assert response["name"] == create_user.name
    assert response["deleted_at"] is not None


def test_delete_company_user_fail_user_is_already_deleted(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_company_other_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    crud.user.delete(
        db,
        email=create_company_other_user.email,
    )
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/users/{create_company_other_user.email}",  # noqa
        headers=normal_user_token_headers,
    )
    r.json()

    assert r.status_code == 400


def test_delete_company_user_fail_request_from_other_company_user(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_subscribed_free_other_company,
    create_other_company_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_other_company.uuid}/users/{create_other_company_user.email}",  # noqa
        headers=normal_user_token_headers,
    )
    r.json()

    assert r.status_code == 403


def test_create_company_subscription_schedule_success_without_coupon(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    mock_stripe_promotion_index_empty,
    mock_stripe_subscription_schedule_create_success_without_coupon,
    mock_stripe_subscription_show_success,
    db: Session,
    teardown,
) -> None:
    data = {
        "plan_id": PlanId.FREE,
        "customer_id": create_company.uuid,
        "description": create_company.name,
        "coupon_code": "",
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/subscription/schedule",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )
    updated_company = r.json()

    assert 200 == r.status_code

    assert re.search(pattern_uuid, updated_company["uuid"]) is not None
    assert (
        re.search(
            pattern_customer_id,
            updated_company["customer_id"],
        )
        is not None
    )
    assert updated_company["name"] == create_company.name
    assert updated_company["phone"] == create_company.phone
    assert datetime.datetime.strptime(
        updated_company["next_paid_at"], "%Y-%m-%dT%H:%M:%S"
    ) == datetime.datetime.fromtimestamp(1664005847)
    assert updated_company["plan_id"] == PlanId.FREE
    assert updated_company["deleted_at"] is None
    assert updated_company["subscription_id"] == customer_company_subscription_id
    assert datetime.datetime.strptime(
        updated_company["renewed_at"], "%Y-%m-%dT%H:%M:%S"
    ) == datetime.datetime.fromtimestamp(customer_company_renewed_at)


def test_create_company_user_success(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "name": customer_company_other_user_name,
        "email": customer_company_other_user_email,
        "password": "password",
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/users",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )
    user = r.json()

    assert 200 == r.status_code

    assert re.search(pattern_uuid, user["company_id"]) is not None
    assert user["email"] == customer_company_other_user_email
    assert user["name"] == customer_company_other_user_name
    assert user["deleted_at"] is None
    assert user["is_active"] is True


def test_create_company_user_fail_when_other_company_user_try(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "name": customer_company_other_user_name,
        "email": customer_company_other_user_email,
        "password": "password",
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/users",  # noqa
        headers=other_company_user_token_headers,
        json=data,
    )

    assert r.status_code == 403


def test_create_company_subscription_schedule_success_with_coupon(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    mock_stripe_promotion_index_success,
    mock_stripe_subscription_schedule_create_success_with_coupon,
    mock_stripe_subscription_show_success,
    db: Session,
    teardown,
) -> None:
    data = {
        "plan_id": PlanId.FREE,
        "customer_id": create_company.uuid,
        "description": create_company.name,
        "coupon_code": "SOMECOUPON",
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/subscription/schedule",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )
    updated_company = r.json()

    assert 200 == r.status_code

    assert re.search(pattern_uuid, updated_company["uuid"]) is not None
    assert (
        re.search(
            r"cus_[0-9a-zA-Z]{13}",
            updated_company["customer_id"],
        )
        is not None
    )
    assert updated_company["name"] == create_company.name
    assert updated_company["phone"] == create_company.phone
    assert datetime.datetime.strptime(
        updated_company["next_paid_at"], "%Y-%m-%dT%H:%M:%S"
    ) == datetime.datetime.fromtimestamp(1664005847)
    assert updated_company["plan_id"] == PlanId.FREE
    assert updated_company["deleted_at"] is None
    assert updated_company["subscription_id"] == customer_company_subscription_id
    assert datetime.datetime.strptime(
        updated_company["renewed_at"], "%Y-%m-%dT%H:%M:%S"
    ) == datetime.datetime.fromtimestamp(customer_company_renewed_at)


def test_create_company_subscription_schedule_fail_with_current_plan_standard(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    # 初期データを修正(plan_idをSTARTERに変更)
    obj_in_company = CompanyUpdate(
        uuid=create_company.uuid,
        name=create_company.name,
        phone=create_company.phone,
        customer_id=create_company.customer_id,
        plan_id=PlanId.STARTER,
        next_paid_at=create_company.next_paid_at,
        subscription_id="",
    )
    crud.company.update(
        db,
        db_obj=create_company,
        obj_in=obj_in_company,
    )

    data = {
        "plan_id": PlanId.FREE,
        "customer_id": create_company.uuid,
        "description": create_company.name,
        "coupon_code": "SOMECOUPON",
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/subscription/schedule",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )
    r.json()

    assert r.status_code == 400


def test_create_company_subscription_schedule_fail_with_current_plan_special(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    # 初期データを修正(plan_idをSPECIALに変更)
    obj_in_company = CompanyUpdate(
        uuid=create_company.uuid,
        name=create_company.name,
        phone=create_company.phone,
        customer_id=create_company.customer_id,
        plan_id=PlanId.BUSINESS,
        next_paid_at=create_company.next_paid_at,
        subscription_id="",
    )
    crud.company.update(
        db,
        db_obj=create_company,
        obj_in=obj_in_company,
    )

    data = {
        "plan_id": PlanId.FREE,
        "customer_id": create_company.uuid,
        "description": create_company.name,
        "coupon_code": "SOMECOUPON",
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/subscription/schedule",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )
    r.json()

    assert r.status_code == 400


def test_create_company_subscription_schedule_fail_while_create_schedule(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    mock_stripe_promotion_index_success,
    mock_stripe_subscription_schedule_create_fail,
    db: Session,
    teardown,
) -> None:
    data = {
        "plan_id": PlanId.FREE,
        "customer_id": create_company.uuid,
        "description": create_company.name,
        "coupon_code": "SOMECOUPON",
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/subscription/schedule",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )
    r.json()

    assert r.status_code == 400


def test_create_company_subscription_schedule_fail_request_from_other_company(
    client: TestClient, teardown_before_test,
    create_subscribed_free_other_company,
    create_company,
    create_other_company_user,
    other_company_user_token_headers,
    mock_stripe_promotion_index_empty,
    mock_stripe_subscription_schedule_create_success_without_coupon,
    mock_stripe_subscription_show_success,
    db: Session,
    teardown,
) -> None:
    data = {
        "plan_id": PlanId.FREE,
        "customer_id": create_company.uuid,
        "description": create_company.name,
        "coupon_code": "",
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/subscription/schedule",  # noqa
        headers=other_company_user_token_headers,
        json=data,
    )
    r.json()

    assert 403 == r.status_code


def test_update_company_subscription_schedule_success_with_upgrade(
    client: TestClient, teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    mock_stripe_subscription_show_success,
    mock_stripe_subscription_schedule_show_success,
    mock_stripe_subscription_schedule_update_success,
    db: Session,
    teardown,
) -> None:
    data = {"plan_id": PlanId.STARTER}

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/subscription/schedule",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )
    res_company = r.json()

    assert r.status_code == 200

    company = crud.company.get_by_uuid(
        db=db,
        uuid=create_subscribed_free_company.uuid,
    )
    assert company is not None

    assert (
        re.search(
            pattern_uuid,
            res_company["uuid"],
        )
        is not None
    )
    assert (
        re.search(
            r"cus_[0-9a-zA-Z]{13}",
            res_company["customer_id"],
        )
        is not None
    )
    assert res_company["name"] == create_subscribed_free_company.name
    assert res_company["phone"] == create_subscribed_free_company.phone
    assert (
        datetime.datetime.strptime(
            res_company["next_paid_at"],
            "%Y-%m-%dT%H:%M:%S",
        )
        == company.next_paid_at
    )
    assert res_company["plan_id"] == company.plan_id
    assert res_company["subscription_id"] == company.subscription_id
    assert (
        datetime.datetime.strptime(res_company["renewed_at"], "%Y-%m-%dT%H:%M:%S")
        == company.renewed_at
    )
    assert (
        datetime.datetime.strptime(res_company["subscribed_at"], "%Y-%m-%dT%H:%M:%S")
        == company.subscribed_at
    )
    assert res_company["deleted_at"] is None


def test_update_company_subscription_schedule_success_with_downgrade(
    client: TestClient, teardown_before_test,
    create_subscribed_standard_company,
    create_user,
    normal_user_token_headers,
    mock_stripe_subscription_show_success,
    mock_stripe_subscription_schedule_show_success,
    mock_stripe_subscription_schedule_update_success,
    db: Session,
    teardown,
) -> None:
    # 初期データを修正(plan_idをSTARTERに変更)
    obj_in_company = CompanyUpdate(
        uuid=create_subscribed_standard_company.uuid,
        name=create_subscribed_standard_company.name,
        phone=create_subscribed_standard_company.phone,
        customer_id=create_subscribed_standard_company.customer_id,
        plan_id=PlanId.STARTER,
        next_paid_at=create_subscribed_standard_company.next_paid_at,
        subscription_id=create_subscribed_standard_company.subscription_id,
        renewed_at=create_subscribed_standard_company.renewed_at,
        subscribed_at=create_subscribed_standard_company.subscribed_at,
    )
    crud.company.update(
        db,
        db_obj=create_subscribed_standard_company,
        obj_in=obj_in_company,
    )

    data = {"plan_id": PlanId.FREE}

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_standard_company.uuid}/subscription/schedule",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )
    res_company = r.json()

    assert r.status_code == 200

    company = crud.company.get_by_uuid(
        db=db,
        uuid=create_subscribed_standard_company.uuid,
    )
    assert company is not None

    assert re.search(pattern_uuid, res_company["uuid"]) is not None
    assert (
        re.search(
            r"cus_[0-9a-zA-Z]{13}",
            res_company["customer_id"],
        )
        is not None
    )
    assert res_company["name"] == create_subscribed_standard_company.name
    assert res_company["phone"] == create_subscribed_standard_company.phone
    assert (
        datetime.datetime.strptime(res_company["next_paid_at"], "%Y-%m-%dT%H:%M:%S")
        == company.next_paid_at
    )  # noqa
    assert res_company["plan_id"] == company.plan_id
    assert res_company["subscription_id"] == company.subscription_id
    assert (
        datetime.datetime.strptime(res_company["renewed_at"], "%Y-%m-%dT%H:%M:%S")
        == company.renewed_at
    )  # noqa
    assert res_company["deleted_at"] is None


def test_update_company_subscription_schedule_fail_from_other_company(
    client: TestClient, teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    mock_stripe_subscription_show_success,
    mock_stripe_subscription_schedule_show_success,
    mock_stripe_subscription_schedule_update_success,
    db: Session,
    teardown,
) -> None:
    data = {"plan_id": PlanId.STARTER}

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/subscription/schedule",  # noqa
        headers=other_company_user_token_headers,
        json=data,
    )
    r.json()

    assert r.status_code == 403


def test_delete_company_success(
    client: TestClient, teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    mock_stripe_payment_methods_delete_success,
    mock_stripe_payment_methods_index_success,
    mock_stripe_subscription_delete_success,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}",  # noqa
        headers=normal_user_token_headers,
        json={},
    )
    updated_company = r.json()

    assert 200 == r.status_code

    assert (
        re.search(
            pattern_uuid,
            updated_company["uuid"],
        )
        is not None
    )
    assert (
        re.search(
            pattern_customer_id,
            updated_company["customer_id"],
        )
        is not None
    )
    assert updated_company["name"] == create_subscribed_free_company.name
    assert updated_company["phone"] == create_subscribed_free_company.phone
    assert updated_company["uuid"] == create_subscribed_free_company.uuid
    assert updated_company["customer_id"] == create_subscribed_free_company.customer_id
    assert updated_company["plan_id"] == PlanId.FREE
    assert updated_company["subscription_id"] == ""
    assert updated_company["next_paid_at"] is None
    assert updated_company["renewed_at"] is None
    assert updated_company["deleted_at"] is not None


def test_delete_company_success_with_payment_is_already_empty(
    client: TestClient, teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    mock_stripe_payment_methods_delete_success,
    mock_stripe_payment_methods_index_success_empty,
    mock_stripe_subscription_delete_success,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}",  # noqa
        headers=normal_user_token_headers,
        json={},
    )
    updated_company = r.json()

    assert 200 == r.status_code

    assert (
        re.search(
            pattern_uuid,
            updated_company["uuid"],
        )
        is not None
    )
    assert (
        re.search(
            pattern_customer_id,
            updated_company["customer_id"],
        )
        is not None
    )
    assert updated_company["name"] == create_subscribed_free_company.name
    assert updated_company["phone"] == create_subscribed_free_company.phone
    assert updated_company["uuid"] == create_subscribed_free_company.uuid
    assert updated_company["customer_id"] == create_subscribed_free_company.customer_id
    assert updated_company["plan_id"] == PlanId.FREE
    assert updated_company["subscription_id"] == ""
    assert updated_company["next_paid_at"] is None
    assert updated_company["renewed_at"] is None
    assert updated_company["deleted_at"] is not None


def test_delete_company_fail_with_subscribed_special_company(
    client: TestClient, teardown_before_test,
    create_subscribed_special_company,
    create_user,
    normal_user_token_headers,
    mock_stripe_payment_methods_delete_success,
    mock_stripe_payment_methods_index_success,
    mock_stripe_subscription_delete_success,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_special_company.uuid}",  # noqa
        headers=normal_user_token_headers,
        json={},
    )
    r.json()

    assert 400 == r.status_code


def test_delete_company_fail_when_subscription_delete_fail(
    client: TestClient, teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    mock_stripe_payment_methods_delete_success,
    mock_stripe_payment_methods_index_success,
    mock_stripe_subscription_delete_fail,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}",  # noqa
        headers=normal_user_token_headers,
        json={},
    )
    r.json()

    assert 400 == r.status_code


def test_delete_company_fail_from_other_company(
    client: TestClient, teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    mock_stripe_payment_methods_delete_success,
    mock_stripe_payment_methods_index_success,
    mock_stripe_subscription_delete_success,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}",  # noqa
        headers=other_company_user_token_headers,
        json={},
    )

    assert 403 == r.status_code


def test_analyze_sds_success(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/analisys",  # noqa
            files={"sds_list": ("test.pdf", f, "application/pdf")},
            data={"note": customer_company_file_note},
            headers=normal_user_token_headers,
        )

    files = crud.file.get_company_files(db=db, company_id=create_company.uuid)

    assert r.status_code == 200
    for file in files:
        assert file.uuid != ""
        assert file.name == "test.pdf"
        assert file.timestamp > 0
        assert file.company_id == create_company.uuid
        assert file.user_id == create_user.uuid
        assert file.deleted_at is None
        assert file.published_at is None
        assert file.note == customer_company_file_note
        assert file.status_id == StatusId.ANALIZED

        assert file.sds.uuid != ""
        assert file.sds.company_id == create_company.uuid
        assert file.sds.file_id != ""
        assert file.sds.data == DEFAULT_DATA
        assert file.sds.deleted_at is None
        assert file.sds.whole_text == ""


def test_analyze_sds_fail_with_request_from_other_company(
    client: TestClient, teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/analisys",  # noqa
            files={"sds_list": ("test.pdf", f, "application/pdf")},
            headers=other_company_user_token_headers,
        )

    files = crud.file.get_company_files(
        db=db, company_id=create_subscribed_free_company.uuid
    )

    assert r.status_code == 403
    assert len(files) == 0


def test_analyze_sds_fail_with_storage_api(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    mock_get_scan_data,
    mock_google_storage_upload_fail,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/analisys",  # noqa
            files={"sds_list": ("test.pdf", f, "application/pdf")},
            headers=normal_user_token_headers,
        )

    files = crud.file.get_company_files(db=db, company_id=create_company.uuid)

    assert r.status_code == 400
    assert len(files) == 1


def test_analyze_sds_success_with_free_and_pass_maximum(
    client: TestClient, teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_files_free_can_upload,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/analisys",  # noqa
            files={"sds_list": ("test.pdf", f, "application/pdf")},
            headers=normal_user_token_headers,
        )

    assert r.status_code == 200


def test_analyze_sds_fail_with_free_and_over_maximum(
    client: TestClient, teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_files_free_cannot_upload,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/analisys",  # noqa
            files={"sds_list": ("test.pdf", f, "application/pdf")},
            headers=normal_user_token_headers,
        )

    assert r.status_code == 400


def test_analyze_sds_success_with_starter_and_pass_maximum(
    client: TestClient, teardown_before_test,
    create_subscribed_standard_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_files_starter_can_upload,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_standard_company.uuid}/analisys",  # noqa
            files={"sds_list": ("test.pdf", f, "application/pdf")},
            headers=normal_user_token_headers,
        )

    assert r.status_code == 200


def test_analyze_sds_fail_with_starter_and_over_maximum(
    client: TestClient, teardown_before_test,
    create_subscribed_standard_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_files_starter_cannot_upload,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_standard_company.uuid}/analisys",  # noqa
            files={"sds_list": ("test.pdf", f, "application/pdf")},
            headers=normal_user_token_headers,
        )

    assert r.status_code == 400


def test_analyze_sds_success_with_business_and_pass_maximum(
    client: TestClient, teardown_before_test,
    create_subscribed_special_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_files_business_can_upload,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_special_company.uuid}/analisys",  # noqa
            files={"sds_list": ("test.pdf", f, "application/pdf")},
            headers=normal_user_token_headers,
        )

    assert r.status_code == 200


def test_analyze_sds_fail_with_business_and_over_maximum(
    client: TestClient, teardown_before_test,
    create_subscribed_special_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_files_business_cannot_upload,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_special_company.uuid}/analisys",  # noqa
            files={"sds_list": ("test.pdf", f, "application/pdf")},
            headers=normal_user_token_headers,
        )

    assert r.status_code == 400


def test_analyze_sds_success_with_enterprise_and_pass_maximum(
    client: TestClient, teardown_before_test,
    create_subscribed_enterprise_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_files_enterprise_can_upload,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_enterprise_company.uuid}/analisys",  # noqa
            files={"sds_list": ("test.pdf", f, "application/pdf")},
            headers=normal_user_token_headers,
        )

    assert r.status_code == 200


def test_get_company_file_data_success(
    client: TestClient, teardown_before_test,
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
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/file/{customer_company_file_uuid}",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert f"b'{response['data']}'" == f"{base64.b64encode(b'success')}"


def test_get_company_file_data_fail_with_storage_error(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    mock_get_signed_url_success,
    mock_get_file_fail,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/file/wrong_uuid",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


def test_get_company_file_data_fail_with_wrong_uuid(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    mock_get_signed_url_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/file/wrong_uuid",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


def test_get_company_file_data_fail_with_request_from_other_company(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    mock_get_signed_url_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/file/{customer_company_file_uuid}",  # noqa
        headers=other_company_user_token_headers,
    )
    r.json()

    assert r.status_code == 403


def test_get_company_files_success(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["files"]) == 1

    for file in response["files"]:
        assert file["name"] == create_file_analisys_completed.name
        assert file["timestamp"] == create_file_analisys_completed.timestamp
        assert file["company_id"] == create_file_analisys_completed.company_id
        assert file[
            "published_at"
        ] == create_file_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert file["revised_at"] == create_file_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert file["country"] == create_file_analisys_completed.country
        assert file["uuid"] == create_file_analisys_completed.uuid
        assert file["user_id"] == create_file_analisys_completed.user_id
        assert file["status_id"] == create_file_analisys_completed.status_id
        assert file["note"] == create_file_analisys_completed.note

        assert len(file["assistant_logs"]) == 0


def test_get_company_files_success_without_assistant_log(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["files"]) == 1

    for file in response["files"]:
        assert file["name"] == create_file_analisys_completed.name
        assert file["timestamp"] == create_file_analisys_completed.timestamp
        assert file["company_id"] == create_file_analisys_completed.company_id
        assert file[
            "published_at"
        ] == create_file_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert file["revised_at"] == create_file_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert file["country"] == create_file_analisys_completed.country
        assert file["uuid"] == create_file_analisys_completed.uuid
        assert file["user_id"] == create_file_analisys_completed.user_id
        assert file["status_id"] == create_file_analisys_completed.status_id
        assert file["note"] == create_file_analisys_completed.note

        assert len(file["assistant_logs"]) == 0


def test_get_company_files_success_hit_keyword(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files?keyword=SDS",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["files"]) == 1

    for file in response["files"]:
        assert file["name"] == create_file_analisys_completed.name
        assert file["timestamp"] == create_file_analisys_completed.timestamp
        assert file["company_id"] == create_file_analisys_completed.company_id
        assert file[
            "published_at"
        ] == create_file_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert file["country"] == create_file_analisys_completed.country
        assert file["uuid"] == create_file_analisys_completed.uuid
        assert file["user_id"] == create_file_analisys_completed.user_id
        assert file["status_id"] == create_file_analisys_completed.status_id
        assert file["note"] == create_file_analisys_completed.note

        assert len(file["assistant_logs"]) == 0


def test_get_company_files_success_hit_multiple_keyword(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files?keyword=SDS&keyword=セラテック",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["files"]) == 1

    for file in response["files"]:
        assert file["name"] == create_file_analisys_completed.name
        assert file["timestamp"] == create_file_analisys_completed.timestamp
        assert file["company_id"] == create_file_analisys_completed.company_id
        assert file[
            "published_at"
        ] == create_file_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert file["country"] == create_file_analisys_completed.country
        assert file["uuid"] == create_file_analisys_completed.uuid
        assert file["user_id"] == create_file_analisys_completed.user_id
        assert file["status_id"] == create_file_analisys_completed.status_id
        assert file["note"] == create_file_analisys_completed.note

        assert len(file["assistant_logs"]) == 0


def test_get_company_files_success_not_hit_keyword(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files?keyword=nothing",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["files"]) == 0


def test_get_company_files_success_not_hit_keyword_multiple_keyword(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files?keyword=SDS&keyword=nothing",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["files"]) == 0


def test_get_company_files_count_success(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files/count",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert response["total"] == 1


def test_get_company_files_count_success_hit_keyword(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files/count?keyword=SDS",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert response["total"] == 1


def test_get_company_files_count_success_hit_multiple_keyword(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files/count?keyword=SDS&keyword=セラテック",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert response["total"] == 1


def test_get_company_files_count_success_not_hit_keyword(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files/count?keyword=nothing",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert response["total"] == 0


def test_get_company_files_count_success_not_hit_keyword_multiple_keyword(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files/count?keyword=SDS&keyword=nothing",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert response["total"] == 0


def test_get_company_files_fail_with_request_from_other_company(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files",  # noqa
        headers=other_company_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_files_success(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files/delete",  # noqa
        data={"file_uuid_list": [create_file_analisys_completed.uuid]},
        headers=normal_user_token_headers,
    )

    files = db.query(File).filter(File.company_id == create_company.uuid).all()

    now = datetime.datetime.now()
    assert r.status_code == 200

    for file in files:
        assert file.id == create_file_analisys_completed.id
        assert file.uuid == create_file_analisys_completed.uuid
        assert file.name == create_file_analisys_completed.name
        assert file.timestamp == create_file_analisys_completed.timestamp
        assert file.company_id == create_file_analisys_completed.company_id
        assert file.user_id == create_file_analisys_completed.user_id
        assert file.published_at == create_file_analisys_completed.published_at
        assert file.revised_at == create_file_analisys_completed.revised_at
        assert file.note == create_file_analisys_completed.note

        # deleted_atだけは更新されている
        assert file.deleted_at == now

        assert file.sds.uuid == create_file_analisys_completed.sds.uuid
        assert file.sds.company_id == create_file_analisys_completed.sds.company_id
        assert file.sds.file_id == create_file_analisys_completed.sds.file_id
        assert file.sds.data == create_file_analisys_completed.sds.data
        assert file.sds.whole_text == create_file_analisys_completed.sds.whole_text
        assert file.sds.company_name == create_file_analisys_completed.sds.company_name

        # deleted_atだけは更新されている
        assert file.sds.deleted_at == now


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_files_success_no_effect_to_other_company_file(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    create_other_company_file_analisys_completed,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files/delete",  # noqa
        data={"file_uuid_list": [create_file_analisys_completed.uuid]},
        headers=normal_user_token_headers,
    )

    own_files = db.query(File).filter(File.company_id == create_company.uuid).all()
    other_company_files = (
        db.query(File)
        .filter(File.company_id == create_subscribed_free_other_company.uuid)
        .all()
    )

    now = datetime.datetime.now()
    assert r.status_code == 200

    for file in own_files:
        assert file.id == create_file_analisys_completed.id
        assert file.uuid == create_file_analisys_completed.uuid
        assert file.name == create_file_analisys_completed.name
        assert file.timestamp == create_file_analisys_completed.timestamp
        assert file.company_id == create_file_analisys_completed.company_id
        assert file.user_id == create_file_analisys_completed.user_id
        assert file.published_at == create_file_analisys_completed.published_at
        assert file.revised_at == create_file_analisys_completed.revised_at
        assert file.note == create_file_analisys_completed.note

        # deleted_atだけは更新されている
        assert file.deleted_at == now

        assert file.sds.uuid == create_file_analisys_completed.sds.uuid
        assert file.sds.company_id == create_file_analisys_completed.sds.company_id
        assert file.sds.file_id == create_file_analisys_completed.sds.file_id
        assert file.sds.data == create_file_analisys_completed.sds.data
        assert file.sds.whole_text == create_file_analisys_completed.sds.whole_text
        assert file.sds.company_name == create_file_analisys_completed.sds.company_name

        # deleted_atだけは更新されている
        assert file.sds.deleted_at == now

    for file in other_company_files:
        assert file.uuid == create_other_company_file_analisys_completed.uuid
        assert file.name == create_other_company_file_analisys_completed.name
        assert file.timestamp == create_other_company_file_analisys_completed.timestamp
        assert (
            file.company_id == create_other_company_file_analisys_completed.company_id
        )
        assert file.user_id == create_other_company_file_analisys_completed.user_id
        assert (
            file.published_at
            == create_other_company_file_analisys_completed.published_at
        )
        assert (
            file.revised_at == create_other_company_file_analisys_completed.revised_at
        )
        assert file.note == create_other_company_file_analisys_completed.note

        # 他の企業のdeleted_atは更新されない
        assert file.deleted_at is None

        assert file.sds.uuid == create_other_company_file_analisys_completed.sds.uuid
        assert (
            file.sds.company_id
            == create_other_company_file_analisys_completed.sds.company_id
        )
        assert (
            file.sds.file_id == create_other_company_file_analisys_completed.sds.file_id
        )
        assert file.sds.data == create_other_company_file_analisys_completed.sds.data
        assert (
            file.sds.whole_text
            == create_other_company_file_analisys_completed.sds.whole_text
        )
        assert (
            file.sds.company_name
            == create_other_company_file_analisys_completed.sds.company_name
        )

        # 他の企業のdeleted_atは更新されない
        assert file.sds.deleted_at is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_files_fail_request_from_other_company(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    create_other_company_file_analisys_completed,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files/delete",  # noqa
        data={"file_uuid_list": [create_file_analisys_completed.uuid]},
        headers=other_company_user_token_headers,
    )

    own_files = db.query(File).filter(File.company_id == create_company.uuid).all()
    other_company_files = (
        db.query(File)
        .filter(File.company_id == create_subscribed_free_other_company.uuid)
        .all()
    )

    assert r.status_code == 403

    # DBに影響が起きてないことをチェック
    for file in own_files:
        assert file.id == create_file_analisys_completed.id
        assert file.uuid == create_file_analisys_completed.uuid
        assert file.name == create_file_analisys_completed.name
        assert file.timestamp == create_file_analisys_completed.timestamp
        assert file.company_id == create_file_analisys_completed.company_id
        assert file.user_id == create_file_analisys_completed.user_id
        assert file.published_at == create_file_analisys_completed.published_at
        assert file.revised_at == create_file_analisys_completed.revised_at
        assert file.note == create_file_analisys_completed.note

        # deleted_atは更新されない
        assert file.deleted_at is None

        assert file.sds.uuid == create_file_analisys_completed.sds.uuid
        assert file.sds.company_id == create_file_analisys_completed.sds.company_id
        assert file.sds.file_id == create_file_analisys_completed.sds.file_id
        assert file.sds.data == create_file_analisys_completed.sds.data
        assert file.sds.whole_text == create_file_analisys_completed.sds.whole_text
        assert file.sds.company_name == create_file_analisys_completed.sds.company_name

        # deleted_atは更新されない
        assert file.sds.deleted_at is None

    for file in other_company_files:
        assert file.uuid == create_other_company_file_analisys_completed.uuid
        assert file.name == create_other_company_file_analisys_completed.name
        assert file.timestamp == create_other_company_file_analisys_completed.timestamp
        assert (
            file.company_id == create_other_company_file_analisys_completed.company_id
        )
        assert file.user_id == create_other_company_file_analisys_completed.user_id
        assert (
            file.published_at
            == create_other_company_file_analisys_completed.published_at
        )
        assert (
            file.revised_at == create_other_company_file_analisys_completed.revised_at
        )
        assert file.note == create_other_company_file_analisys_completed.note

        # 他の企業のdeleted_atは更新されない
        assert file.deleted_at is None

        assert file.sds.uuid == create_other_company_file_analisys_completed.sds.uuid
        assert (
            file.sds.company_id
            == create_other_company_file_analisys_completed.sds.company_id
        )
        assert (
            file.sds.file_id == create_other_company_file_analisys_completed.sds.file_id
        )
        assert file.sds.data == create_other_company_file_analisys_completed.sds.data
        assert (
            file.sds.whole_text
            == create_other_company_file_analisys_completed.sds.whole_text
        )
        assert (
            file.sds.company_name
            == create_other_company_file_analisys_completed.sds.company_name
        )

        # 他の企業のdeleted_atは更新されない
        assert file.sds.deleted_at is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_files_fail_request_file_uuid_list_is_empty(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files/delete",  # noqa
        data={"file_uuid_list": []},
        headers=normal_user_token_headers,
    )

    files = db.query(File).filter(File.company_id == create_company.uuid).all()
    assert r.status_code == 422

    # からの場合は何も変更を起こさないが、DBに影響が起きてないことをチェック
    for file in files:
        assert file.id == create_file_analisys_completed.id
        assert file.uuid == create_file_analisys_completed.uuid
        assert file.name == create_file_analisys_completed.name
        assert file.timestamp == create_file_analisys_completed.timestamp
        assert file.company_id == create_file_analisys_completed.company_id
        assert file.user_id == create_file_analisys_completed.user_id
        assert file.published_at == create_file_analisys_completed.published_at
        assert file.revised_at == create_file_analisys_completed.revised_at
        assert file.note == create_file_analisys_completed.note

        # deleted_atは更新されない
        assert file.deleted_at is None

        assert file.sds.uuid == create_file_analisys_completed.sds.uuid
        assert file.sds.company_id == create_file_analisys_completed.sds.company_id
        assert file.sds.file_id == create_file_analisys_completed.sds.file_id
        assert file.sds.data == create_file_analisys_completed.sds.data
        assert file.sds.whole_text == create_file_analisys_completed.sds.whole_text
        assert file.sds.company_name == create_file_analisys_completed.sds.company_name

        # deleted_atは更新されない
        assert file.sds.deleted_at is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_files_fail_request_file_uuid_list_is_None(
    client: TestClient, teardown_before_test,
    create_company,
    create_user,
    create_file_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/files/delete",  # noqa
        data={"file_uuid_list": None},
        headers=normal_user_token_headers,
    )

    files = db.query(File).filter(File.company_id == create_company.uuid).all()
    assert r.status_code == 422

    # DBに影響が起きてないことをチェック
    for file in files:
        assert file.id == create_file_analisys_completed.id
        assert file.uuid == create_file_analisys_completed.uuid
        assert file.name == create_file_analisys_completed.name
        assert file.timestamp == create_file_analisys_completed.timestamp
        assert file.company_id == create_file_analisys_completed.company_id
        assert file.user_id == create_file_analisys_completed.user_id
        assert file.published_at == create_file_analisys_completed.published_at
        assert file.revised_at == create_file_analisys_completed.revised_at
        assert file.note == create_file_analisys_completed.note

        # deleted_atは更新されない
        assert file.deleted_at is None

        assert file.sds.uuid == create_file_analisys_completed.sds.uuid
        assert file.sds.company_id == create_file_analisys_completed.sds.company_id
        assert file.sds.file_id == create_file_analisys_completed.sds.file_id
        assert file.sds.data == create_file_analisys_completed.sds.data
        assert file.sds.whole_text == create_file_analisys_completed.sds.whole_text
        assert file.sds.company_name == create_file_analisys_completed.sds.company_name

        # deleted_atは更新されない
        assert file.sds.deleted_at is None
