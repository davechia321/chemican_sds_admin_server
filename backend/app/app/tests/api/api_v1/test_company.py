import datetime
import re
from venv import create

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud
from app.core.config import settings
from app.enum.enum import PlanId
from app.schemas.company import CompanyUpdate
from app.tests.constant.seed import (
    customer_company_renewed_at,
    customer_company_subscription_id,
)
from app.tests.utils.utils import random_email, random_lower_string


def test_create_company_with_user_success(
    client: TestClient, mock_stripe_customer_create_success, db: Session, teardown,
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
    r = client.post(f"{settings.API_V1_STR}/companies/", json=data)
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
    assert created_company["next_paid_at"] == None
    assert created_company["renewed_at"] == None
    assert created_company["plan_id"] == PlanId.NOT_SUBSCRIBED
    assert created_company["subscription_id"] == ""
    assert len(created_company["users"]) == 1

    for user in created_company["users"]:
        assert (
            re.search(
                r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
                user["company_id"],
            )
            is not None
        )
        assert user["email"] == email
        assert user["name"] == username
        assert user["is_active"] == True
        assert user["is_superuser"] == False

    user = crud.user.get_by_email(db, email=email)


def test_create_company_with_user_fail_create_stripe_account(
    client: TestClient, mock_stripe_customer_create_fail, db: Session, teardown,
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
    r = client.post(f"{settings.API_V1_STR}/companies/", json=data)
    response = r.json()

    assert 400 == r.status_code
    assert response["detail"] == "Bad Request"


def test_create_company_subscription_schedule_success_without_coupon(
    client: TestClient,
    create_company,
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
        f"{settings.API_V1_STR}/companies/{create_company.uuid}/subscription/schedule",
        json=data,
    )
    updated_company = r.json()

    assert 200 == r.status_code

    assert (
        re.search(
            r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
            updated_company["uuid"],
        )
        is not None
    )
    assert re.search(r"cus_[0-9a-zA-Z]{13}", updated_company["customer_id"]) is not None
    assert updated_company["name"] == create_company.name
    assert datetime.datetime.strptime(
        updated_company["next_paid_at"], "%Y-%m-%dT%H:%M:%S"
    ) == datetime.datetime.fromtimestamp(1664005847)
    assert updated_company["plan_id"] == PlanId.FREE
    assert updated_company["subscription_id"] == customer_company_subscription_id
    assert datetime.datetime.strptime(
        updated_company["renewed_at"], "%Y-%m-%dT%H:%M:%S"
    ) == datetime.datetime.fromtimestamp(customer_company_renewed_at)


def test_create_company_subscription_schedule_success_with_coupon(
    client: TestClient,
    create_company,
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
        f"{settings.API_V1_STR}/companies/{create_company.uuid}/subscription/schedule",
        json=data,
    )
    updated_company = r.json()

    assert 200 == r.status_code

    assert (
        re.search(
            r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
            updated_company["uuid"],
        )
        is not None
    )
    assert re.search(r"cus_[0-9a-zA-Z]{13}", updated_company["customer_id"]) is not None
    assert updated_company["name"] == create_company.name
    assert datetime.datetime.strptime(
        updated_company["next_paid_at"], "%Y-%m-%dT%H:%M:%S"
    ) == datetime.datetime.fromtimestamp(1664005847)
    assert updated_company["plan_id"] == PlanId.FREE
    assert updated_company["subscription_id"] == customer_company_subscription_id
    assert datetime.datetime.strptime(
        updated_company["renewed_at"], "%Y-%m-%dT%H:%M:%S"
    ) == datetime.datetime.fromtimestamp(customer_company_renewed_at)


def test_create_company_subscription_schedule_fail_with_current_plan_free(
    client: TestClient, create_company, db: Session, teardown,
) -> None:
    # 初期データを修正(plan_idをFREEに変更)
    obj_in_company = CompanyUpdate(
        uuid=create_company.uuid,
        name=create_company.name,
        customer_id=create_company.customer_id,
        plan_id=PlanId.FREE,
        next_paid_at=create_company.next_paid_at,
        subscription_id="",
    )
    crud.company.update(
        db, db_obj=create_company, obj_in=obj_in_company,
    )

    data = {
        "plan_id": PlanId.FREE,
        "customer_id": create_company.uuid,
        "description": create_company.name,
        "coupon_code": "SOMECOUPON",
    }

    r = client.post(
        f"{settings.API_V1_STR}/companies/{create_company.uuid}/subscription/schedule",
        json=data,
    )
    r.json()

    assert r.status_code == 400


def test_create_company_subscription_schedule_fail_with_current_plan_standard(
    client: TestClient, create_company, db: Session, teardown,
) -> None:
    # 初期データを修正(plan_idをSTANDARDに変更)
    obj_in_company = CompanyUpdate(
        uuid=create_company.uuid,
        name=create_company.name,
        customer_id=create_company.customer_id,
        plan_id=PlanId.STANDARD,
        next_paid_at=create_company.next_paid_at,
        subscription_id="",
    )
    crud.company.update(
        db, db_obj=create_company, obj_in=obj_in_company,
    )

    data = {
        "plan_id": PlanId.FREE,
        "customer_id": create_company.uuid,
        "description": create_company.name,
        "coupon_code": "SOMECOUPON",
    }

    r = client.post(
        f"{settings.API_V1_STR}/companies/{create_company.uuid}/subscription/schedule",
        json=data,
    )
    r.json()

    assert r.status_code == 400


def test_create_company_subscription_schedule_fail_with_current_plan_special(
    client: TestClient, create_company, db: Session, teardown,
) -> None:
    # 初期データを修正(plan_idをSPECIALに変更)
    obj_in_company = CompanyUpdate(
        uuid=create_company.uuid,
        name=create_company.name,
        customer_id=create_company.customer_id,
        plan_id=PlanId.SPECIAL,
        next_paid_at=create_company.next_paid_at,
        subscription_id="",
    )
    crud.company.update(
        db, db_obj=create_company, obj_in=obj_in_company,
    )

    data = {
        "plan_id": PlanId.FREE,
        "customer_id": create_company.uuid,
        "description": create_company.name,
        "coupon_code": "SOMECOUPON",
    }

    r = client.post(
        f"{settings.API_V1_STR}/companies/{create_company.uuid}/subscription/schedule",
        json=data,
    )
    r.json()

    assert r.status_code == 400


def test_create_company_subscription_schedule_fail_while_create_schedule(
    client: TestClient,
    create_company,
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
        f"{settings.API_V1_STR}/companies/{create_company.uuid}/subscription/schedule",
        json=data,
    )
    r.json()

    assert r.status_code == 400


def test_update_company_next_paid_at_success(
    client: TestClient,
    create_subscribed_company,
    mock_webhook_payment_intent_succeed,
    mock_stripe_customer_show_success,
    mock_stripe_subscription_show_success,
    mock_stripe_subscription_schedule_show_success,
    db: Session,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_V1_STR}/companies/subscription/schedule/next_paid_at", json={},
    )
    updated_company = r.json()

    assert 200 == r.status_code

    assert (
        re.search(
            r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
            updated_company["uuid"],
        )
        is not None
    )
    assert re.search(r"cus_[0-9a-zA-Z]{13}", updated_company["customer_id"]) is not None
    assert updated_company["name"] == create_subscribed_company.name
    assert datetime.datetime.strptime(
        updated_company["next_paid_at"], "%Y-%m-%dT%H:%M:%S"
    ) == datetime.datetime.fromtimestamp(1664005847)
    assert updated_company["plan_id"] == PlanId.FREE
    assert updated_company["subscription_id"] == customer_company_subscription_id
    assert datetime.datetime.strptime(
        updated_company["renewed_at"], "%Y-%m-%dT%H:%M:%S"
    ) == datetime.datetime.fromtimestamp(customer_company_renewed_at)


def test_update_company_subscription_schedule_success_with_upgrade(
    client: TestClient,
    create_subscribed_company,
    mock_stripe_subscription_show_success,
    mock_stripe_subscription_schedule_show_success,
    mock_stripe_subscription_schedule_update_success,
    db: Session,
    teardown,
) -> None:
    data = {"plan_id": PlanId.STANDARD}

    r = client.put(
        f"{settings.API_V1_STR}/companies/{create_subscribed_company.uuid}/subscription/schedule",
        json=data,
    )
    res_company = r.json()

    assert r.status_code == 200

    company = crud.company.get_by_uuid(db=db, uuid=create_subscribed_company.uuid,)

    assert (
        re.search(
            r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
            res_company["uuid"],
        )
        is not None
    )
    assert re.search(r"cus_[0-9a-zA-Z]{13}", res_company["customer_id"]) is not None
    assert res_company["name"] == create_subscribed_company.name
    assert (
        datetime.datetime.strptime(res_company["next_paid_at"], "%Y-%m-%dT%H:%M:%S")
        == company.next_paid_at
    )
    assert res_company["plan_id"] == company.plan_id
    assert res_company["subscription_id"] == company.subscription_id
    assert res_company["renewed_at"] == company.renewed_at


def test_update_company_subscription_schedule_success_with_downgrade(
    client: TestClient,
    create_subscribed_company,
    mock_stripe_subscription_show_success,
    mock_stripe_subscription_schedule_show_success,
    mock_stripe_subscription_schedule_update_success,
    db: Session,
    teardown,
) -> None:
    # 初期データを修正(plan_idをFREEに変更)
    obj_in_company = CompanyUpdate(
        uuid=create_subscribed_company.uuid,
        name=create_subscribed_company.name,
        customer_id=create_subscribed_company.customer_id,
        plan_id=PlanId.STANDARD,
        next_paid_at=create_subscribed_company.next_paid_at,
        subscription_id=create_subscribed_company.subscription_id,
        renewed_at=create_subscribed_company.renewed_at,
    )
    crud.company.update(
        db, db_obj=create_subscribed_company, obj_in=obj_in_company,
    )

    data = {"plan_id": PlanId.FREE}

    r = client.put(
        f"{settings.API_V1_STR}/companies/{create_subscribed_company.uuid}/subscription/schedule",
        json=data,
    )
    res_company = r.json()

    assert r.status_code == 200

    company = crud.company.get_by_uuid(db=db, uuid=create_subscribed_company.uuid,)

    assert (
        re.search(
            r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
            res_company["uuid"],
        )
        is not None
    )
    assert re.search(r"cus_[0-9a-zA-Z]{13}", res_company["customer_id"]) is not None
    assert res_company["name"] == create_subscribed_company.name
    assert (
        datetime.datetime.strptime(res_company["next_paid_at"], "%Y-%m-%dT%H:%M:%S")
        == company.next_paid_at
    )
    assert res_company["plan_id"] == company.plan_id
    assert res_company["subscription_id"] == company.subscription_id
    assert res_company["renewed_at"] == company.renewed_at


def test_update_company_subscription_schedule_fail_with_downgrade_plan_id_not_subscribed(
    client: TestClient,
    create_subscribed_company,
    mock_stripe_subscription_show_success,
    mock_stripe_subscription_schedule_show_success,
    mock_stripe_subscription_schedule_update_success,
    db: Session,
    teardown,
) -> None:
    # 初期データを修正(plan_idをSTANDARDに変更)
    obj_in_company = CompanyUpdate(
        uuid=create_subscribed_company.uuid,
        name=create_subscribed_company.name,
        customer_id=create_subscribed_company.customer_id,
        plan_id=PlanId.STANDARD,
        next_paid_at=create_subscribed_company.next_paid_at,
        subscription_id=create_subscribed_company.subscription_id,
        renewed_at=create_subscribed_company.renewed_at,
    )
    crud.company.update(
        db, db_obj=create_subscribed_company, obj_in=obj_in_company,
    )

    data = {"plan_id": PlanId.NOT_SUBSCRIBED}

    r = client.put(
        f"{settings.API_V1_STR}/companies/{create_subscribed_company.uuid}/subscription/schedule",
        json=data,
    )
    r.json()

    assert r.status_code == 422
