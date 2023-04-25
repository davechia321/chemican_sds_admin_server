import base64
import datetime
import re
import time
import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session, joinedload, noload, subqueryload

from app import crud
from app.constant.enum import PlanId, RoleId, StatusId
from app.core.config import settings
from app.models import (
    Sds,
    SdsProduct,
    SdsSection3,
    SdsSection8ACGIH,
    SdsSection8JSOH,
    SdsSection8DNELDMEL,
)
from app.schemas.company import CompanyUpdate
from app.tests.constant.regex import pattern_customer_id, pattern_uuid
from app.tests.constant.seed import (
    customer_company_other_user_email,
    customer_company_other_user_name,
    customer_company_renewed_at,
    customer_company_sds_note,
    customer_company_sds_uuid,
    customer_company_subscription_id,
    customer_company_user_phone,
    customer_company_user_position,
    customer_company_user_department,
    customer_company_other_user_phone,
    customer_company_other_user_position,
    customer_company_other_user_department,
)

from app.tests.utils.utils import random_email, random_lower_string


def test_get_company_sdses_success_with_keyword_from_name_column(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keywordList=消毒液",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_analisys_completed.name
        assert sds["timestamp"] == create_sds_analisys_completed.timestamp
        assert sds["company_id"] == create_sds_analisys_completed.company_id
        assert sds[
            "published_at"
        ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_analisys_completed.uuid
        assert sds["updated_by"] == create_sds_analisys_completed.updated_by
        assert sds["status_id"] == create_sds_analisys_completed.status_id
        assert sds["note"] == create_sds_analisys_completed.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_keyword_from_cas_number_column(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keywordList=123-111-4444",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_analisys_completed.name
        assert sds["timestamp"] == create_sds_analisys_completed.timestamp
        assert sds["company_id"] == create_sds_analisys_completed.company_id
        assert sds[
            "published_at"
        ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_analisys_completed.uuid
        assert sds["updated_by"] == create_sds_analisys_completed.updated_by
        assert sds["status_id"] == create_sds_analisys_completed.status_id
        assert sds["note"] == create_sds_analisys_completed.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_keyword_from_chemical_name_column(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keywordList=エタノール",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_analisys_completed.name
        assert sds["timestamp"] == create_sds_analisys_completed.timestamp
        assert sds["company_id"] == create_sds_analisys_completed.company_id
        assert sds[
            "published_at"
        ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_analisys_completed.uuid
        assert sds["updated_by"] == create_sds_analisys_completed.updated_by
        assert sds["status_id"] == create_sds_analisys_completed.status_id
        assert sds["note"] == create_sds_analisys_completed.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_keyword_from_filename_column(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keywordList=test",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_analisys_completed.name
        assert sds["timestamp"] == create_sds_analisys_completed.timestamp
        assert sds["company_id"] == create_sds_analisys_completed.company_id
        assert sds[
            "published_at"
        ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_analisys_completed.uuid
        assert sds["updated_by"] == create_sds_analisys_completed.updated_by
        assert sds["status_id"] == create_sds_analisys_completed.status_id
        assert sds["note"] == create_sds_analisys_completed.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_filename_material_name_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keywordList=test&keywordList=エタノール",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_analisys_completed.name
        assert sds["timestamp"] == create_sds_analisys_completed.timestamp
        assert sds["company_id"] == create_sds_analisys_completed.company_id
        assert sds[
            "published_at"
        ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_analisys_completed.uuid
        assert sds["updated_by"] == create_sds_analisys_completed.updated_by
        assert sds["status_id"] == create_sds_analisys_completed.status_id
        assert sds["note"] == create_sds_analisys_completed.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_filename_cas_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keywordList=test&keywordList=123-111-4444",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_analisys_completed.name
        assert sds["timestamp"] == create_sds_analisys_completed.timestamp
        assert sds["company_id"] == create_sds_analisys_completed.company_id
        assert sds[
            "published_at"
        ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_analisys_completed.uuid
        assert sds["updated_by"] == create_sds_analisys_completed.updated_by
        assert sds["status_id"] == create_sds_analisys_completed.status_id
        assert sds["note"] == create_sds_analisys_completed.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_filename_product_name_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keywordList=test&keywordList=消毒",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_analisys_completed.name
        assert sds["timestamp"] == create_sds_analisys_completed.timestamp
        assert sds["company_id"] == create_sds_analisys_completed.company_id
        assert sds[
            "published_at"
        ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_analisys_completed.uuid
        assert sds["updated_by"] == create_sds_analisys_completed.updated_by
        assert sds["status_id"] == create_sds_analisys_completed.status_id
        assert sds["note"] == create_sds_analisys_completed.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_cas_material_name_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keywordList=エタノール&keywordList=123-111-4444",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_analisys_completed.name
        assert sds["timestamp"] == create_sds_analisys_completed.timestamp
        assert sds["company_id"] == create_sds_analisys_completed.company_id
        assert sds[
            "published_at"
        ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_analisys_completed.uuid
        assert sds["updated_by"] == create_sds_analisys_completed.updated_by
        assert sds["status_id"] == create_sds_analisys_completed.status_id
        assert sds["note"] == create_sds_analisys_completed.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_cas_product_name_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keywordList=消毒&keywordList=123-111-4444",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_analisys_completed.name
        assert sds["timestamp"] == create_sds_analisys_completed.timestamp
        assert sds["company_id"] == create_sds_analisys_completed.company_id
        assert sds[
            "published_at"
        ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_analisys_completed.uuid
        assert sds["updated_by"] == create_sds_analisys_completed.updated_by
        assert sds["status_id"] == create_sds_analisys_completed.status_id
        assert sds["note"] == create_sds_analisys_completed.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_product_name_material_name_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keywordList=消毒&keywordList=エタノール",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_analisys_completed.name
        assert sds["timestamp"] == create_sds_analisys_completed.timestamp
        assert sds["company_id"] == create_sds_analisys_completed.company_id
        assert sds[
            "published_at"
        ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_analisys_completed.uuid
        assert sds["updated_by"] == create_sds_analisys_completed.updated_by
        assert sds["status_id"] == create_sds_analisys_completed.status_id
        assert sds["note"] == create_sds_analisys_completed.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_fail_with_double_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keywordList=thisisnotmatch&keywordList=エタノール",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 0


def test_get_company_sdses_fail_with_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keywordList=no_data",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 0


def test_get_company_payment_methods_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    mock_stripe_payment_methods_index_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/payment/methods",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200

    assert len(response["data"]) == 1


def test_get_company_payment_methods_success_empty(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    mock_stripe_payment_methods_index_success_empty,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/payment/methods",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200

    assert len(response["data"]) == 0


def test_get_company_payment_methods_fail_with_other_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    mock_stripe_payment_methods_index_success_empty,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/payment/methods",  # noqa
        headers=other_company_user_token_headers,
    )

    assert r.status_code == 403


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
        assert user["first_name"] == create_user.first_name
        assert user["last_name"] == create_user.last_name
        assert user["middle_name"] == create_user.middle_name
        assert user["deleted_at"] is None
        assert user["is_active"] is True
        assert user["role_id"] == RoleId.DEFAULT
        assert user["phone"] == create_user.phone
        assert user["position"] == create_user.position
        assert user["department"] == create_user.department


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
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": password,
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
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
        assert user["first_name"] == username
        assert user["last_name"] == username
        assert user["middle_name"] == username
        assert user["deleted_at"] is None
        assert user["is_active"] is True
        assert user["role_id"] == RoleId.DEFAULT
        assert user["phone"] == customer_company_user_phone
        assert user["position"] == customer_company_user_position
        assert user["department"] == customer_company_user_department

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
        "first_name": username,
        "last_name": username,
        "middle_name": username,
        "email": email,
        "password": password,
        "company_name": company_name,
        "phone": customer_company_user_phone,
        "position": customer_company_user_position,
        "department": customer_company_user_department,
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
        "phone": "",
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}",  # noqa
        json=data,
        headers=normal_user_token_headers,
    )

    assert r.status_code == 422


def test_update_company_fail_when_other_company_user_request(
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
    client: TestClient,
    teardown_before_test,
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
    assert response["first_name"] == create_user.first_name
    assert response["last_name"] == create_user.last_name
    assert response["middle_name"] == create_user.middle_name
    assert response["deleted_at"] is not None


def test_delete_company_user_fail_user_is_already_deleted(
    client: TestClient,
    teardown_before_test,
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
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_other_company.uuid}/users/{create_other_company_user.email}",  # noqa
        headers=normal_user_token_headers,
    )
    r.json()

    assert r.status_code == 403


def test_create_company_subscription_schedule_success_without_coupon(
    client: TestClient,
    teardown_before_test,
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
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "first_name": customer_company_other_user_name,
        "last_name": customer_company_other_user_name,
        "middle_name": customer_company_other_user_name,
        "email": customer_company_other_user_email,
        "password": "password",
        "phone": customer_company_other_user_phone,
        "position": customer_company_other_user_position,
        "department": customer_company_other_user_department,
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
    assert user["first_name"] == customer_company_other_user_name
    assert user["last_name"] == customer_company_other_user_name
    assert user["middle_name"] == customer_company_other_user_name
    assert user["deleted_at"] is None
    assert user["is_active"] is True
    assert user["phone"] == customer_company_other_user_phone
    assert user["position"] == customer_company_other_user_position
    assert user["department"] == customer_company_other_user_department


def test_create_company_user_fail_when_other_company_user_try(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "first_name": customer_company_other_user_name,
        "last_name": customer_company_other_user_name,
        "middle_name": customer_company_other_user_name,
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
    client: TestClient,
    teardown_before_test,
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
    client: TestClient,
    teardown_before_test,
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
        renewed_at=None,
        subscribed_at=None,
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
    client: TestClient,
    teardown_before_test,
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
        renewed_at=None,
        subscribed_at=None,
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
    client: TestClient,
    teardown_before_test,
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
    client: TestClient,
    teardown_before_test,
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
    client: TestClient,
    teardown_before_test,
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
    client: TestClient,
    teardown_before_test,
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
    client: TestClient,
    teardown_before_test,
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
    client: TestClient,
    teardown_before_test,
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
    client: TestClient,
    teardown_before_test,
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
    client: TestClient,
    teardown_before_test,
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
    client: TestClient,
    teardown_before_test,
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
    client: TestClient,
    teardown_before_test,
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


def test_post_sds_get_signed_url_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "upload_filename": upload_filename,
            "timestamp": timestamp,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/get_signed_url",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 200

    response_data = r.json()
    assert response_data[0]["sds_uuid"] == sds_uuid
    assert response_data[0]["filename"] == "test.pdf"
    assert response_data[0]["timestamp"] == timestamp
    assert response_data[0]["upload_filename"] == upload_filename
    assert response_data[0]["note"] == customer_company_sds_note


def test_post_sds_get_signed_url_fail_with_storage_api(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    mock_put_signed_url_fail,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/get_signed_url",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 400


def test_post_sds_get_signed_url_success_with_free_and_pass_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_free_can_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/get_signed_url",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 200


def test_post_sds_get_signed_url_fail_with_free_and_over_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_free_cannot_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/get_signed_url",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 400


def test_post_sds_get_signed_url_success_with_starter_and_pass_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_standard_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_starter_can_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_standard_company.uuid}/get_signed_url",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )
    assert r.status_code == 200


def test_post_sds_get_signed_url_fail_with_starter_and_over_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_standard_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_starter_cannot_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_standard_company.uuid}/get_signed_url",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 400


def test_post_sds_get_signed_url_success_with_business_and_pass_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_special_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_business_can_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_special_company.uuid}/get_signed_url",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 200


def test_post_sds_get_signed_url_fail_with_business_and_over_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_special_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_business_cannot_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_special_company.uuid}/get_signed_url",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 400


def test_post_sds_get_signed_url_success_with_enterprise_and_pass_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_enterprise_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_enterprise_can_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_enterprise_company.uuid}/get_signed_url",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 200


def test_analyze_sds_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/analisys",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    sdses = crud.sds.get_sdses(db=db, company_id=create_company.uuid)

    assert r.status_code == 200
    assert len(sdses) == 1
    for sds in sdses:
        assert sds.uuid == sds_uuid
        assert sds.name == filename
        assert sds.company_id == create_company.uuid
        assert sds.updated_by == create_user.uuid
        assert sds.deleted_at is None
        assert sds.published_at is None
        assert sds.note == customer_company_sds_note
        assert sds.status_id == StatusId.ASSORT

        assert sds.id != 0
        assert sds.note == "備考欄です"
        assert sds.published_at is None
        assert sds.revised_at is None
        assert sds.status_id == StatusId.ASSORT
        assert sds.timestamp is not None


def test_analyze_sds_fail_with_request_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/analisys",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    sdses = crud.sds.get_sdses(
        db=db, company_id=create_subscribed_free_other_company.uuid
    )

    assert r.status_code == 200
    assert len(sdses) == 0


def test_analyze_sds_success_with_free_and_pass_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_free_can_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/analisys",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 200


def test_analyze_sds_fail_with_free_and_over_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_free_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_free_cannot_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/analisys",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 400


def test_analyze_sds_success_with_starter_and_pass_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_standard_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_starter_can_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_standard_company.uuid}/analisys",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 200


def test_analyze_sds_fail_with_starter_and_over_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_standard_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_starter_cannot_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_standard_company.uuid}/analisys",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 400


def test_analyze_sds_success_with_business_and_pass_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_special_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_business_can_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_special_company.uuid}/analisys",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 200


def test_analyze_sds_fail_with_business_and_over_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_special_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_business_cannot_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_special_company.uuid}/analisys",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 400


def test_analyze_sds_success_with_enterprise_and_pass_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_enterprise_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_enterprise_can_upload,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_enterprise_company.uuid}/analisys",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 200


def test_get_company_sds_data_success(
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
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sds/{customer_company_sds_uuid}",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert f"b'{response['data']}'" == f"{base64.b64encode(b'success')}"


def test_get_company_sds_data_fail_with_storage_error(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    mock_get_signed_url_success,
    mock_get_file_fail,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sds/wrong_uuid",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


def test_get_company_sds_data_fail_with_wrong_uuid(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    mock_get_signed_url_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sds/wrong_uuid",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


def test_get_company_sds_data_fail_with_request_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    mock_get_signed_url_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sds/{customer_company_sds_uuid}",  # noqa
        headers=other_company_user_token_headers,
    )
    r.json()

    assert r.status_code == 403


def test_get_company_sdses_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_analisys_completed.name
        assert sds["timestamp"] == create_sds_analisys_completed.timestamp
        assert sds["company_id"] == create_sds_analisys_completed.company_id
        assert sds[
            "published_at"
        ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_analisys_completed.uuid
        assert sds["updated_by"] == create_sds_analisys_completed.updated_by
        assert sds["status_id"] == create_sds_analisys_completed.status_id
        assert sds["note"] == create_sds_analisys_completed.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1
        assert sds["sds_products"][0]["sds_section2_label"] is not None
        assert sds["sds_products"][0]["sds_section2_ghs"] is not None
        assert (
            len(sds["sds_products"][0]["sds_section2_ghs_reproductive_toxicities"]) == 0
        )
        assert (
            len(sds["sds_products"][0]["sds_section2_ghs_toxicity_repeated_exposures"])
            == 0
        )
        assert (
            len(sds["sds_products"][0]["sds_section2_ghs_toxicity_single_exposures"])
            == 0
        )
        assert len(sds["sds_section3_list"]) == 0
        assert len(sds["sds_section9_list"]) == 0

        assert sds["sds_section14"] is None


def test_get_company_sdses_success_without_assistant_log(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1

    for sds in response["sdses"]:
        assert sds["name"] == create_sds_analisys_completed.name
        assert sds["timestamp"] == create_sds_analisys_completed.timestamp
        assert sds["company_id"] == create_sds_analisys_completed.company_id
        assert sds[
            "published_at"
        ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_analisys_completed.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_analisys_completed.uuid
        assert sds["updated_by"] == create_sds_analisys_completed.updated_by
        assert sds["status_id"] == create_sds_analisys_completed.status_id
        assert sds["note"] == create_sds_analisys_completed.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_count_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/count",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert response["total"] == 1


def test_get_company_sdses_fail_with_request_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses",  # noqa
        headers=other_company_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_success_with_analisys_completed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_analisys_completed.uuid]},
        headers=normal_user_token_headers,
    )

    sdses = (
        db.query(Sds)
        .filter(Sds.company_id == create_company.uuid)
        .options(joinedload(Sds.sds_products))
        .all()
    )

    now = datetime.datetime.now()
    assert r.status_code == 200

    for sds in sdses:
        assert sds.id == create_sds_analisys_completed.id
        assert sds.uuid == create_sds_analisys_completed.uuid
        assert sds.name == create_sds_analisys_completed.name
        assert sds.timestamp == create_sds_analisys_completed.timestamp
        assert sds.company_id == create_sds_analisys_completed.company_id
        assert sds.updated_by == create_sds_analisys_completed.updated_by
        assert sds.published_at == create_sds_analisys_completed.published_at
        assert sds.revised_at == create_sds_analisys_completed.revised_at
        assert sds.note == create_sds_analisys_completed.note

        # deleted_atだけは更新されている
        assert sds.deleted_at == now

        assert sds.status_id == create_sds_analisys_completed.status_id
        assert sds.timestamp == create_sds_analisys_completed.timestamp
        assert sds.name == create_sds_analisys_completed.name

        assert len(sds.sds_products) == 1


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_success_with_cross_checking_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_analisys_cross_check_done.uuid]},
        headers=normal_user_token_headers,
    )

    sdses = (
        db.query(Sds)
        .filter(Sds.company_id == create_company.uuid)
        .options(joinedload(Sds.sds_products))
        .all()
    )

    now = datetime.datetime.now()
    assert r.status_code == 200

    for sds in sdses:
        assert sds.id == create_sds_analisys_cross_check_done.id
        assert sds.uuid == create_sds_analisys_cross_check_done.uuid
        assert sds.name == create_sds_analisys_cross_check_done.name
        assert sds.timestamp == create_sds_analisys_cross_check_done.timestamp
        assert sds.company_id == create_sds_analisys_cross_check_done.company_id
        assert sds.updated_by == create_sds_analisys_cross_check_done.updated_by
        assert sds.published_at == create_sds_analisys_cross_check_done.published_at
        assert sds.revised_at == create_sds_analisys_cross_check_done.revised_at
        assert sds.note == create_sds_analisys_cross_check_done.note

        # deleted_atだけは更新されている
        assert sds.deleted_at == now

        assert sds.status_id == create_sds_analisys_cross_check_done.status_id
        assert sds.timestamp == create_sds_analisys_cross_check_done.timestamp
        assert sds.name == create_sds_analisys_cross_check_done.name

        assert len(sds.sds_products) == 1


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_fail_with_assistant_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_checking,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_analisys_checking.uuid]},
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_fail_with_assistant_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_analisys_assistant_done.uuid]},
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_fail_with_cross_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_checking,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_analisys_cross_checking.uuid]},
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_success_with_processed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_processed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_analisys_processed.uuid]},
        headers=normal_user_token_headers,
    )

    sdses = (
        db.query(Sds)
        .filter(Sds.company_id == create_company.uuid)
        .options(joinedload(Sds.sds_products))
        .all()
    )

    now = datetime.datetime.now()
    assert r.status_code == 200

    for sds in sdses:
        assert sds.id == create_sds_analisys_processed.id
        assert sds.uuid == create_sds_analisys_processed.uuid
        assert sds.name == create_sds_analisys_processed.name
        assert sds.timestamp == create_sds_analisys_processed.timestamp
        assert sds.company_id == create_sds_analisys_processed.company_id
        assert sds.updated_by == create_sds_analisys_processed.updated_by
        assert sds.published_at == create_sds_analisys_processed.published_at
        assert sds.revised_at == create_sds_analisys_processed.revised_at
        assert sds.note == create_sds_analisys_processed.note

        # deleted_atだけは更新されている
        assert sds.deleted_at == now

        assert sds.status_id == create_sds_analisys_processed.status_id
        assert sds.timestamp == create_sds_analisys_processed.timestamp
        assert sds.name == create_sds_analisys_processed.name

        assert len(sds.sds_products) == 1


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_success_with_completed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_completed.uuid]},
        headers=normal_user_token_headers,
    )

    sdses = (
        db.query(Sds)
        .filter(Sds.company_id == create_company.uuid)
        .options(joinedload(Sds.sds_products))
        .all()
    )

    now = datetime.datetime.now()
    assert r.status_code == 200

    for sds in sdses:
        assert sds.id == create_sds_completed.id
        assert sds.uuid == create_sds_completed.uuid
        assert sds.name == create_sds_completed.name
        assert sds.timestamp == create_sds_completed.timestamp
        assert sds.company_id == create_sds_completed.company_id
        assert sds.updated_by == create_sds_completed.updated_by
        assert sds.published_at == create_sds_completed.published_at
        assert sds.revised_at == create_sds_completed.revised_at
        assert sds.note == create_sds_completed.note

        # deleted_atだけは更新されている
        assert sds.deleted_at == now

        assert sds.status_id == create_sds_completed.status_id
        assert sds.timestamp == create_sds_completed.timestamp
        assert sds.name == create_sds_completed.name

        assert len(sds.sds_products) == 1


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_success_no_effect_to_other_company_sds(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    create_other_company_sds_analisys_completed,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_analisys_completed.uuid]},
        headers=normal_user_token_headers,
    )

    own_sdses = (
        db.query(Sds)
        .filter(Sds.company_id == create_company.uuid)
        .options(joinedload(Sds.sds_products))
        .all()
    )
    other_company_sdses = (
        db.query(Sds)
        .filter(Sds.company_id == create_subscribed_free_other_company.uuid)
        .options(joinedload(Sds.sds_products))
        .all()
    )

    now = datetime.datetime.now()
    assert r.status_code == 200

    for sds in own_sdses:
        assert sds.id == create_sds_analisys_completed.id
        assert sds.uuid == create_sds_analisys_completed.uuid
        assert sds.name == create_sds_analisys_completed.name
        assert sds.timestamp == create_sds_analisys_completed.timestamp
        assert sds.company_id == create_sds_analisys_completed.company_id
        assert sds.updated_by == create_sds_analisys_completed.updated_by
        assert sds.published_at == create_sds_analisys_completed.published_at
        assert sds.revised_at == create_sds_analisys_completed.revised_at
        assert sds.note == create_sds_analisys_completed.note
        assert sds.id == create_sds_analisys_completed.id
        assert sds.status_id == create_sds_analisys_completed.status_id
        assert sds.timestamp == create_sds_analisys_completed.timestamp
        assert sds.uuid == create_sds_analisys_completed.uuid

        assert len(sds.sds_products) == 1

        # deleted_atだけは更新されている
        assert sds.deleted_at == now

    for sds in other_company_sdses:
        assert sds.uuid == create_other_company_sds_analisys_completed.uuid
        assert sds.name == create_other_company_sds_analisys_completed.name
        assert sds.timestamp == create_other_company_sds_analisys_completed.timestamp
        assert sds.company_id == create_other_company_sds_analisys_completed.company_id
        assert sds.updated_by == create_other_company_sds_analisys_completed.updated_by
        assert (
            sds.published_at == create_other_company_sds_analisys_completed.published_at
        )
        assert sds.revised_at == create_other_company_sds_analisys_completed.revised_at
        assert sds.note == create_other_company_sds_analisys_completed.note

        # 他の企業のdeleted_atは更新されない
        assert sds.deleted_at is None

        assert sds.id == create_other_company_sds_analisys_completed.id
        assert sds.status_id == create_other_company_sds_analisys_completed.status_id
        assert sds.timestamp == create_other_company_sds_analisys_completed.timestamp
        assert len(sds.sds_products) == 1
        for product in sds.sds_products:
            assert (
                product.name
                == create_other_company_sds_analisys_completed.sds_products[0].name
            )
            assert (
                product.sds_id
                == create_other_company_sds_analisys_completed.sds_products[0].sds_id
            )


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_fail_request_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    create_other_company_sds_analisys_completed,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_analisys_completed.uuid]},
        headers=other_company_user_token_headers,
    )

    own_sdses = (
        db.query(Sds)
        .filter(Sds.company_id == create_company.uuid)
        .options(joinedload(Sds.sds_products))
        .all()
    )
    other_company_sdses = (
        db.query(Sds)
        .filter(Sds.company_id == create_subscribed_free_other_company.uuid)
        .options(joinedload(Sds.sds_products))
        .all()
    )

    assert r.status_code == 403

    # DBに影響が起きてないことをチェック
    for sds in own_sdses:
        assert sds.id == create_sds_analisys_completed.id
        assert sds.uuid == create_sds_analisys_completed.uuid
        assert sds.name == create_sds_analisys_completed.name
        assert sds.timestamp == create_sds_analisys_completed.timestamp
        assert sds.company_id == create_sds_analisys_completed.company_id
        assert sds.updated_by == create_sds_analisys_completed.updated_by
        assert sds.published_at == create_sds_analisys_completed.published_at
        assert sds.revised_at == create_sds_analisys_completed.revised_at
        assert sds.note == create_sds_analisys_completed.note
        assert len(sds.sds_products) == 1

        # deleted_atは更新されない
        assert sds.deleted_at is None

        assert sds.status_id == create_sds_analisys_completed.status_id

    for sds in other_company_sdses:
        assert sds.uuid == create_other_company_sds_analisys_completed.uuid
        assert sds.name == create_other_company_sds_analisys_completed.name
        assert sds.timestamp == create_other_company_sds_analisys_completed.timestamp
        assert sds.company_id == create_other_company_sds_analisys_completed.company_id
        assert sds.updated_by == create_other_company_sds_analisys_completed.updated_by
        assert (
            sds.published_at == create_other_company_sds_analisys_completed.published_at
        )
        assert sds.revised_at == create_other_company_sds_analisys_completed.revised_at
        assert sds.note == create_other_company_sds_analisys_completed.note
        assert sds.status_id == create_other_company_sds_analisys_completed.status_id

        # 他の企業のdeleted_atは更新されない
        assert sds.deleted_at is None
        assert len(sds.sds_products) == 1
        for product in sds.sds_products:
            assert (
                product.name
                == create_other_company_sds_analisys_completed.sds_products[0].name
            )
            assert (
                product.sds_id
                == create_other_company_sds_analisys_completed.sds_products[0].sds_id
            )


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_fail_request_sds_uuid_list_is_empty(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": []},
        headers=normal_user_token_headers,
    )

    sdses = (
        db.query(Sds)
        .filter(Sds.company_id == create_company.uuid)
        .options(joinedload(Sds.sds_products))
        .all()
    )
    assert r.status_code == 422

    # からの場合は何も変更を起こさないが、DBに影響が起きてないことをチェック
    for sds in sdses:
        assert sds.id == create_sds_analisys_completed.id
        assert sds.uuid == create_sds_analisys_completed.uuid
        assert sds.name == create_sds_analisys_completed.name
        assert sds.timestamp == create_sds_analisys_completed.timestamp
        assert sds.company_id == create_sds_analisys_completed.company_id
        assert sds.updated_by == create_sds_analisys_completed.updated_by
        assert sds.published_at == create_sds_analisys_completed.published_at
        assert sds.revised_at == create_sds_analisys_completed.revised_at
        assert sds.note == create_sds_analisys_completed.note
        assert sds.status_id == create_sds_analisys_completed.status_id
        assert len(sds.sds_products) == 1

        # deleted_atは更新されない
        assert sds.deleted_at is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_fail_request_sds_uuid_list_is_None(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": None},
        headers=normal_user_token_headers,
    )

    sdses = (
        db.query(Sds)
        .filter(Sds.company_id == create_company.uuid)
        .options(joinedload(Sds.sds_products))
        .all()
    )
    assert r.status_code == 422

    # DBに影響が起きてないことをチェック
    for sds in sdses:
        assert sds.id == create_sds_analisys_completed.id
        assert sds.uuid == create_sds_analisys_completed.uuid
        assert sds.name == create_sds_analisys_completed.name
        assert sds.timestamp == create_sds_analisys_completed.timestamp
        assert sds.company_id == create_sds_analisys_completed.company_id
        assert sds.updated_by == create_sds_analisys_completed.updated_by
        assert sds.published_at == create_sds_analisys_completed.published_at
        assert sds.revised_at == create_sds_analisys_completed.revised_at
        assert sds.note == create_sds_analisys_completed.note
        assert len(sds.sds_products) == 1

        # deleted_atは更新されない
        assert sds.deleted_at is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_company_sds_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_cross_check_done,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "note": "test",
        "status_id": StatusId.PROCESSED,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "un_number": "1294",
        "sds_section8_list": ["あり"],
        "products": [
            {
                "name": "乾燥剤",
                "sds_section2_label": {
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                },
                "sds_section2_ghs": {
                    "explosives": "不安定爆発物 / Unstable Explosive",
                    "flammable_gases": "区分1 / Category1",
                    "aerosols": "区分1 / Category1",
                    "oxidizing_gases": "区分1 / Category1",
                    "gases_under_pressure": "圧縮ガス / Compressed gas",
                    "flammable_liquids": "区分1 / Category1",
                    "flammable_solids": "区分1 / Category1",
                    "self_reactive": "タイプ A / TypeA",
                    "pyrophoric_liquids": "区分1 / Category1",
                    "pyrophoric_solids": "区分1 / Category1",
                    "self_heating": "区分1 / Category1",
                    "substances_and_mixtures": "区分1 / Category1",
                    "oxidizing_liquids": "区分1 / Category1",
                    "oxidizing_solids": "区分1 / Category1",
                    "organic_peroxides": "タイプ A / TypeA",
                    "corrosive_to_metals": "区分1 / Category1",
                    "desensitized_explosives": "区分1 / Category1",
                    "acute_toxicity_oral": "区分1 / Category1",
                    "acute_toxicity_dermal": "区分1 / Category1",
                    "acute_toxicity_inhalation_gases": "区分1 / Category1",
                    "acute_toxicity_inhalation_vapours": "区分1 / Category1",
                    "acute_toxicity_inhalation_dusts": "区分1 / Category1",
                    "acute_toxicity_inhalation_mists": "区分1 / Category1",
                    "skin_corrosion_irritation": "区分1A / Category1A",
                    "serious_eye_damage_irritation": "区分1 / Category1",
                    "respiratory_sensitization": "区分1 / Category1",
                    "skin_sensitization": "区分1 / Category1",
                    "germ_cell_mutagenicity": "区分1A / Category1A",
                    "carcinogenicity": "区分1A / Category1A",
                    "aspiration_hazard": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_acute": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_long_term": "区分1 / Category1",
                    "hazardous_to_the_ozone_layer": "区分1 / Category1",
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                    },
                    {
                        "text": "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)",
                    },  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
                    },
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {"text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"},
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰",
                        "concentration": "100%",
                        "encs_number": "1999",
                        "ishl_number": "1999",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-34-55",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "100-000-000",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "100-000-000",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "100-000-000",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "生石灰01",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末",
                        "flash_point": "1200℃",
                        "physical_condition": "粉末",
                        "form": "粉末",
                        "measurement_method": "COC",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社",
                        "phone": "0122300001",
                        "address": "東京都千代田区中央1-1-1",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社",
                        "phone": "0120111222",
                        "address": "千葉県千葉市西区1-22-2",
                    },
                ],
            },
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/{create_sds_analisys_cross_check_done.uuid}",  # noqa
        json=data,
        headers=normal_user_token_headers,
    )
    print(r.json())
    sds: Sds = (
        db.query(Sds)
        .filter(Sds.uuid == create_sds_analisys_cross_check_done.uuid)
        .options(
            subqueryload(Sds.sds_products)
            .options(subqueryload(SdsProduct.sds_section2_label))
            .options(subqueryload(SdsProduct.sds_section2_ghs))
            .options(subqueryload(SdsProduct.sds_section2_ghs_reproductive_toxicities))
            .options(
                subqueryload(SdsProduct.sds_section2_ghs_toxicity_repeated_exposures)
            )
            .options(
                subqueryload(SdsProduct.sds_section2_ghs_toxicity_single_exposures)
            )
            .options(
                subqueryload(SdsProduct.sds_section3_list).options(
                    subqueryload(SdsSection3.sds_section3_cas_list)
                )
            )
            .options(subqueryload(SdsProduct.sds_section9_list))
            .options(subqueryload(SdsProduct.sds_section1_manufacturers))
            .options(subqueryload(SdsProduct.sds_section1_importers))
            .options(subqueryload(SdsProduct.sds_section8_acgih_list))
            .options(subqueryload(SdsProduct.sds_section8_dnel_dmel_list))
            .options(subqueryload(SdsProduct.sds_section8_jsoh_list))
            .options(subqueryload(SdsProduct.sds_section15_list))
        )
        .options(noload(Sds.sds_section3_list))
        .options(subqueryload(Sds.sds_section8_list))
        .options(noload(Sds.sds_section9_list))
        .options(subqueryload(Sds.sds_section14))
        .first()
    )

    assert r.status_code == 200

    assert sds.id == create_sds_analisys_cross_check_done.id
    assert sds.uuid == create_sds_analisys_cross_check_done.uuid
    assert sds.name == create_sds_analisys_cross_check_done.name
    assert sds.timestamp == create_sds_analisys_cross_check_done.timestamp
    assert sds.company_id == create_sds_analisys_cross_check_done.company_id
    assert sds.updated_by == create_sds_analisys_cross_check_done.updated_by
    assert sds.published_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.revised_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.note == data["note"]
    assert sds.deleted_at is None

    assert sds.status_id == data["status_id"]

    assert (
        sds.sds_products[0].sds_section2_ghs.explosives == "不安定爆発物 / Unstable Explosive"
    )
    assert sds.sds_products[0].sds_section2_ghs.flammable_gases == "区分1 / Category1"
    assert sds.sds_products[0].sds_section2_ghs.aerosols == "区分1 / Category1"
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_gases == "区分1 / Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.gases_under_pressure
        == "圧縮ガス / Compressed gas"
    )
    assert sds.sds_products[0].sds_section2_ghs.flammable_liquids == "区分1 / Category1"
    assert sds.sds_products[0].sds_section2_ghs.flammable_solids == "区分1 / Category1"
    assert sds.sds_products[0].sds_section2_ghs.self_reactive == "タイプ A / TypeA"
    assert sds.sds_products[0].sds_section2_ghs.pyrophoric_liquids == "区分1 / Category1"
    assert sds.sds_products[0].sds_section2_ghs.pyrophoric_solids == "区分1 / Category1"
    assert sds.sds_products[0].sds_section2_ghs.self_heating == "区分1 / Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.substances_and_mixtures
        == "区分1 / Category1"
    )
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_liquids == "区分1 / Category1"
    assert sds.sds_products[0].sds_section2_ghs.oxidizing_solids == "区分1 / Category1"
    assert sds.sds_products[0].sds_section2_ghs.organic_peroxides == "タイプ A / TypeA"
    assert sds.sds_products[0].sds_section2_ghs.corrosive_to_metals == "区分1 / Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.desensitized_explosives
        == "区分1 / Category1"
    )
    assert sds.sds_products[0].sds_section2_ghs.acute_toxicity_oral == "区分1 / Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_dermal == "区分1 / Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_gases
        == "区分1 / Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_vapours
        == "区分1 / Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_dusts
        == "区分1 / Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_mists
        == "区分1 / Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.skin_corrosion_irritation
        == "区分1A / Category1A"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.serious_eye_damage_irritation
        == "区分1 / Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.respiratory_sensitization
        == "区分1 / Category1"
    )
    assert sds.sds_products[0].sds_section2_ghs.skin_sensitization == "区分1 / Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.germ_cell_mutagenicity
        == "区分1A / Category1A"
    )
    assert sds.sds_products[0].sds_section2_ghs.carcinogenicity == "区分1A / Category1A"
    assert sds.sds_products[0].sds_section2_ghs.aspiration_hazard == "区分1 / Category1"
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
        == "区分1 / Category1"
    )
    assert (
        sds.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
        == "区分1 / Category1"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_ozone_layer
        == "区分1 / Category1"
    )

    sds.sds_products[0].sds_section2_ghs_reproductive_toxicities.sort(
        key=lambda x: x.id
    )
    assert len(sds.sds_products[0].sds_section2_ghs_reproductive_toxicities) == 2
    assert (
        sds.sds_products[0].sds_section2_ghs_reproductive_toxicities[0].text
        == "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
    )
    assert (
        sds.sds_products[0].sds_section2_ghs_reproductive_toxicities[1].text
        == "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)"  # noqa
    )

    assert len(sds.sds_products[0].sds_section2_ghs_toxicity_single_exposures) == 1
    assert (
        sds.sds_products[0].sds_section2_ghs_toxicity_single_exposures[0].text
        == "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
    )

    assert len(sds.sds_products[0].sds_section2_ghs_toxicity_repeated_exposures) == 1
    assert (
        sds.sds_products[0].sds_section2_ghs_toxicity_repeated_exposures[0].text
        == "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"
    )

    assert len(sds.sds_section8_list) == 1
    for section8 in sds.sds_section8_list:
        assert section8.skin_protection == "あり"

    assert len(sds.sds_products) == 1
    assert sds.sds_products[0].name == "乾燥剤"

    assert (
        sds.sds_products[0].sds_section2_label.bomb
        == data["products"][0]["sds_section2_label"]["bomb"]
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire
        == data["products"][0]["sds_section2_label"]["fire"]
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire_circle
        == data["products"][0]["sds_section2_label"]["fire_circle"]
    )
    assert (
        sds.sds_products[0].sds_section2_label.gas
        == data["products"][0]["sds_section2_label"]["gas"]
    )
    assert (
        sds.sds_products[0].sds_section2_label.corrosion
        == data["products"][0]["sds_section2_label"]["corrosion"]
    )
    assert (
        sds.sds_products[0].sds_section2_label.toxic
        == data["products"][0]["sds_section2_label"]["toxic"]
    )
    assert (
        sds.sds_products[0].sds_section2_label.exclamation
        == data["products"][0]["sds_section2_label"]["exclamation"]
    )
    assert (
        sds.sds_products[0].sds_section2_label.health
        == data["products"][0]["sds_section2_label"]["health"]
    )
    assert (
        sds.sds_products[0].sds_section2_label.environment
        == data["products"][0]["sds_section2_label"]["environment"]
    )
    assert (
        sds.sds_products[0].sds_section2_label.signal_words
        == data["products"][0]["sds_section2_label"]["signal_words"]
    )

    assert len(sds.sds_products[0].sds_section1_importers) == 1
    assert sds.sds_products[0].sds_section1_importers[0].name == "山下多商事株式会社"
    assert sds.sds_products[0].sds_section1_importers[0].address == "東京都千代田区中央1-1-1"
    assert sds.sds_products[0].sds_section1_importers[0].phone == "0122300001"
    assert len(sds.sds_products[0].sds_section1_manufacturers) == 1
    assert sds.sds_products[0].sds_section1_manufacturers[0].name == "山下工業株式会社"
    assert sds.sds_products[0].sds_section1_manufacturers[0].address == "千葉県千葉市西区1-22-2"
    assert sds.sds_products[0].sds_section1_manufacturers[0].phone == "0120111222"

    assert len(sds.sds_products[0].sds_section3_list) == 1
    assert sds.sds_products[0].sds_section3_list[0].material_name == "生石灰"  # noqa
    assert sds.sds_products[0].sds_section3_list[0].concentration == "100%"
    assert sds.sds_products[0].sds_section3_list[0].encs_number == "1999"
    assert sds.sds_products[0].sds_section3_list[0].ishl_number == "1999"
    assert len(sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list) == 1
    assert (
        sds.sds_products[0].sds_section3_list[0].sds_section3_cas_list[0].cas_number
        == "12-34-55"
    )

    assert len(sds.sds_products[0].sds_section8_acgih_list) == 1
    for section8 in sds.sds_products[0].sds_section8_acgih_list:
        assert section8.category == "TLV-TWA"
        assert section8.ppm == "100ppm"
        assert section8.amount == "10mg<"
        assert section8.other == "メモ"
        for material in section8.material_list:
            assert material.material_name == "生石灰00"
            for cas in material.cas_list:
                assert cas.cas_number == "100-000-000"

    assert len(sds.sds_products[0].sds_section8_dnel_dmel_list) == 1
    for section8 in sds.sds_products[0].sds_section8_dnel_dmel_list:
        assert section8.category_user == "作業者"
        assert section8.category_term == "Long-term"
        assert section8.category_dust_route == "経皮 / Dermal"
        assert section8.category_measurement == "Systemic"
        assert section8.ppm == "10ppm"
        assert section8.amount == "1mg <"
        assert section8.other == "その他"
        for material in section8.material_list:
            assert material.material_name == "生石灰00"
            for cas in material.cas_list:
                assert cas.cas_number == "100-000-000"

    assert len(sds.sds_products[0].sds_section8_jsoh_list) == 1
    for section8 in sds.sds_products[0].sds_section8_jsoh_list:
        assert section8.category_concentration == "許容濃度"
        assert section8.category_dust == "第1種粉塵"
        assert section8.category_dust_respirable == "吸入性粉塵・粉塵"
        assert section8.ppm == "200ppm"
        assert section8.amount == "1ng <"
        assert section8.other == "メモ"
        for material in section8.material_list:
            assert material.material_name == "生石灰00"
            for cas in material.cas_list:
                assert cas.cas_number == "100-000-000"
    assert len(sds.sds_products[0].sds_section8_jsoh_list) == 1
    for section8 in sds.sds_products[0].sds_section8_jsoh_list:
        assert section8.category_concentration == "許容濃度"
        assert section8.category_dust == "第1種粉塵"
        assert section8.category_dust_respirable == "吸入性粉塵・粉塵"
        assert section8.ppm == "200ppm"
        assert section8.amount == "1ng <"
        assert section8.other == "メモ"
        for material in section8.material_list:
            assert material.material_name == "生石灰00"
            for cas in material.cas_list:
                assert cas.cas_number == "100-000-000"
    assert len(sds.sds_products[0].sds_section15_list) == 1
    for section15 in sds.sds_products[0].sds_section15_list:
        assert section15.law == "化審法"
        assert section15.regulation1 == "regulation1"
        assert section15.regulation2 == "regulation2"
        assert section15.regulation3 == "regulation3"
        assert section15.regulation4 == "regulation4"
        assert section15.regulation5 == "regulation5"
        assert section15.applicable == True
        for material in section8.material_list:
            assert material.material_name == "生石灰01"
            for cas in material.cas_list:
                assert cas.cas_number in [
                    "121-111-111",
                    "212-222-222",
                    "323-333-333",
                ]

    assert len(sds.sds_products[0].sds_section9_list) == 1
    assert sds.sds_products[0].sds_section9_list
    assert sds.sds_products[0].sds_section9_list[0].condition == "粉末"
    assert sds.sds_products[0].sds_section9_list[0].flash_point == "1200℃"
    assert sds.sds_products[0].sds_section9_list[0].physical_condition == "粉末"
    assert sds.sds_products[0].sds_section9_list[0].form == "粉末"
    assert sds.sds_products[0].sds_section9_list[0].measurement_method == "COC"

    assert sds.sds_section14.un_number == "1294"


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_company_sds_fail_with_invalid_sds_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "note": "test",
        "status_id": StatusId.ASSISTANT_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "un_number": "1294",
        "sds_section8_list": ["あり"],
        "products": [
            {
                "name": "乾燥剤",
                "sds_section2_ghs": {
                    "explosives": "不安定爆発物 / Unstable Explosive",
                    "flammable_gases": "区分1 / Category1",
                    "aerosols": "区分1 危険 ; DangerCategory1",
                    "oxidizing_gases": "区分1 / Category1",
                    "gases_under_pressure": "圧縮ガス / Compressed gas",
                    "flammable_liquids": "区分1 / Category1",
                    "flammable_solids": "区分1 / Category1",
                    "self_reactive": "タイプ A / TypeA",
                    "pyrophoric_liquids": "区分1 / Category1",
                    "pyrophoric_solids": "区分1 / Category1",
                    "self_heating": "区分1 / Category1",
                    "substances_and_mixtures": "区分1 / Category1",
                    "oxidizing_liquids": "区分1 / Category1",
                    "oxidizing_solids": "区分1 / Category1",
                    "organic_peroxides": "タイプ A / TypeA",
                    "corrosive_to_metals": "区分1 / Category1",
                    "desensitized_explosives": "区分1 / Category1",
                    "acute_toxicity_oral": "区分1 / Category1",
                    "acute_toxicity_dermal": "区分1 / Category1",
                    "acute_toxicity_inhalation_gases": "区分1 / Category1",
                    "acute_toxicity_inhalation_vapours": "区分1 / Category1",
                    "acute_toxicity_inhalation_dusts": "区分1 / Category1",
                    "acute_toxicity_inhalation_mists": "区分1 / Category1",
                    "skin_corrosion_irritation": "区分1A / Category1A",
                    "serious_eye_damage_irritation": "区分1 / Category1",
                    "respiratory_sensitization": "区分1 / Category1",
                    "skin_sensitization": "区分1 / Category1",
                    "germ_cell_mutagenicity": "区分1A / Category1A",
                    "carcinogenicity": "区分1A / Category1A",
                    "aspiration_hazard": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_acute": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_long_term": "区分1 / Category1",
                    "hazardous_to_the_ozone_layer": "区分1 / Category1",
                },
                "sds_section2_label": {
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                    },
                    {
                        "text": "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)",
                    },  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
                    },
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {"text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"},
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰",
                        "concentration": "100%",
                        "encs_number": "1999",
                        "ishl_number": "1999",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-34-55",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "100-000-000",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "100-000-000",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "100-000-000",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "生石灰01",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末",
                        "flash_point": "1200℃",
                        "physical_condition": "粉末",
                        "form": "粉末",
                        "measurement_method": "COC",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社",
                        "phone": "0122300001",
                        "address": "東京都千代田区中央1-1-1",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社",
                        "phone": "0120111222",
                        "address": "千葉県千葉市西区1-22-2",
                    },
                ],
            },
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/invalid_uuid",  # noqa
        json=data,
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_company_sds_fail_with_other_company_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    create_other_company_sds_analisys_completed,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "note": "test",
        "status_id": StatusId.ASSISTANT_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "un_number": "1294",
        "sds_section8_list": ["あり"],
        "products": [
            {
                "name": "乾燥剤",
                "sds_section2_ghs": {
                    "explosives": "不安定爆発物 / Unstable Explosive",
                    "flammable_gases": "区分1 / Category1",
                    "aerosols": "区分1 / Category1",
                    "oxidizing_gases": "区分1 / Category1",
                    "gases_under_pressure": "圧縮ガス / Compressed gas",
                    "flammable_liquids": "区分1 / Category1",
                    "flammable_solids": "区分1 / Category1",
                    "self_reactive": "タイプ A / TypeA",
                    "pyrophoric_liquids": "区分1 / Category1",
                    "pyrophoric_solids": "区分1 / Category1",
                    "self_heating": "区分1 / Category1",
                    "substances_and_mixtures": "区分1 / Category1",
                    "oxidizing_liquids": "区分1 / Category1",
                    "oxidizing_solids": "区分1 / Category1",
                    "organic_peroxides": "タイプ A / TypeA",
                    "corrosive_to_metals": "区分1 / Category1",
                    "desensitized_explosives": "区分1 / Category1",
                    "acute_toxicity_oral": "区分1 / Category1",
                    "acute_toxicity_dermal": "区分1 / Category1",
                    "acute_toxicity_inhalation_gases": "区分1 / Category1",
                    "acute_toxicity_inhalation_vapours": "区分1 / Category1",
                    "acute_toxicity_inhalation_dusts": "区分1 / Category1",
                    "acute_toxicity_inhalation_mists": "区分1 / Category1",
                    "skin_corrosion_irritation": "区分1A / Category1A",
                    "serious_eye_damage_irritation": "区分1 / Category1",
                    "respiratory_sensitization": "区分1 / Category1",
                    "skin_sensitization": "区分1 / Category1",
                    "germ_cell_mutagenicity": "区分1A / Category1A",
                    "carcinogenicity": "区分1A / Category1A",
                    "aspiration_hazard": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_acute": "区分1 / Category1",
                    "hazardous_to_the_aquatic_environment_long_term": "区分1 / Category1",
                    "hazardous_to_the_ozone_layer": "区分1 / Category1",
                },
                "sds_section2_label": {
                    "bomb": True,
                    "fire": False,
                    "fire_circle": True,
                    "gas": False,
                    "corrosion": True,
                    "toxic": False,
                    "exclamation": True,
                    "health": False,
                    "environment": True,
                    "signal_words": "危険 ; Danger",
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                    "区分1A / Category1A(授乳に対するまたは授乳を介した影響 / Effects on or Through Lactation|授乳影響 / Lactation Effects|水頭症 / Hydrocephalus)",  # noqa
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"
                ],
                "sds_section3_list": [
                    {
                        "material_name": "生石灰",
                        "concentration": "100%",
                        "encs_number": "1999",
                        "ishl_number": "1999",
                        "sds_section3_cas_list": [
                            {
                                "cas_number": "12-34-55",
                            },
                        ],
                    },
                ],
                "sds_section8_acgih_list": [
                    {
                        "category": "TLV-TWA",
                        "ppm": "100ppm",
                        "amount": "10mg<",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "100-000-000",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "ppm": "10ppm",
                        "amount": "1mg <",
                        "other": "その他",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "100-000-000",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section8_jsoh_list": [
                    {
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "ppm": "200ppm",
                        "amount": "1ng <",
                        "other": "メモ",
                        "material_list": [
                            {
                                "material_name": "生石灰00",
                                "cas_list": [
                                    {
                                        "cas_number": "100-000-000",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "sds_section15_list": [
                    {
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "material_list": [
                            {
                                "cas_list": [
                                    {"cas_number": "121-111-111"},
                                    {"cas_number": "212-222-222"},
                                    {"cas_number": "323-333-333"},
                                ],
                                "material_name": "生石灰01",
                            }
                        ],
                    }
                ],
                "sds_section9_list": [
                    {
                        "condition": "粉末",
                        "flash_point": "1200℃",
                        "physical_condition": "粉末",
                        "form": "粉末",
                        "measurement_method": "COC",
                    },
                ],
                "importers": [
                    {
                        "name": "山下多商事株式会社",
                        "phone": "0122300001",
                        "address": "東京都千代田区中央1-1-1",
                    },
                ],
                "manufacturers": [
                    {
                        "name": "山下工業株式会社",
                        "phone": "0120111222",
                        "address": "千葉県千葉市西区1-22-2",
                    },
                ],
            },
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/{create_sds_analisys_completed.uuid}",  # noqa
        json=data,
        headers=other_company_user_token_headers,
    )

    assert r.status_code == 403


def test_get_company_sds_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/{create_sds_analisys_completed.uuid}",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200

    assert response["sds"]["name"] == create_sds_analisys_completed.name
    assert response["sds"]["timestamp"] == create_sds_analisys_completed.timestamp
    assert response["sds"]["company_id"] == create_sds_analisys_completed.company_id
    assert response["sds"][
        "published_at"
    ] == create_sds_analisys_completed.published_at.strftime("%Y-%m-%d")
    assert response["sds"][
        "revised_at"
    ] == create_sds_analisys_completed.revised_at.strftime("%Y-%m-%d")
    assert response["sds"]["uuid"] == create_sds_analisys_completed.uuid
    assert response["sds"]["updated_by"] == create_sds_analisys_completed.updated_by
    assert response["sds"]["status_id"] == create_sds_analisys_completed.status_id
    assert response["sds"]["note"] == create_sds_analisys_completed.note

    assert len(response["sds"]["assistant_logs"]) == 0
    assert len(response["sds"]["sds_section8_list"]) == 1
    for section8 in response["sds"]["sds_section8_list"]:
        assert section8["skin_protection"] == "あり"
    assert len(response["sds"]["sds_products"]) == 1
    for product in response["sds"]["sds_products"]:
        assert len(product["sds_section8_jsoh_list"]) == 1
        assert len(product["sds_section2_ghs_reproductive_toxicities"]) == 0
        assert len(product["sds_section2_ghs_toxicity_repeated_exposures"]) == 0
        assert len(product["sds_section2_ghs_toxicity_single_exposures"]) == 0

        assert product["sds_section2_label"]["bomb"] == False
        assert product["sds_section2_label"]["fire"] == False
        assert product["sds_section2_label"]["fire_circle"] == False
        assert product["sds_section2_label"]["gas"] == False
        assert product["sds_section2_label"]["corrosion"] == False
        assert product["sds_section2_label"]["toxic"] == False
        assert product["sds_section2_label"]["exclamation"] == False
        assert product["sds_section2_label"]["health"] == False
        assert product["sds_section2_label"]["environment"] == False
        assert product["sds_section2_label"]["signal_words"] == ""

        assert product["sds_section2_ghs"]["explosives"] == ""
        assert product["sds_section2_ghs"]["flammable_gases"] == ""
        assert product["sds_section2_ghs"]["aerosols"] == ""
        assert product["sds_section2_ghs"]["oxidizing_gases"] == ""
        assert product["sds_section2_ghs"]["gases_under_pressure"] == ""
        assert product["sds_section2_ghs"]["flammable_liquids"] == ""
        assert product["sds_section2_ghs"]["flammable_solids"] == ""
        assert product["sds_section2_ghs"]["self_reactive"] == ""
        assert product["sds_section2_ghs"]["pyrophoric_liquids"] == ""
        assert product["sds_section2_ghs"]["pyrophoric_solids"] == ""
        assert product["sds_section2_ghs"]["self_heating"] == ""
        assert product["sds_section2_ghs"]["substances_and_mixtures"] == ""
        assert product["sds_section2_ghs"]["oxidizing_liquids"] == ""
        assert product["sds_section2_ghs"]["oxidizing_solids"] == ""
        assert product["sds_section2_ghs"]["organic_peroxides"] == ""
        assert product["sds_section2_ghs"]["corrosive_to_metals"] == ""
        assert product["sds_section2_ghs"]["desensitized_explosives"] == ""
        assert product["sds_section2_ghs"]["acute_toxicity_oral"] == ""
        assert product["sds_section2_ghs"]["acute_toxicity_dermal"] == ""
        assert product["sds_section2_ghs"]["acute_toxicity_inhalation_gases"] == ""
        assert product["sds_section2_ghs"]["acute_toxicity_inhalation_vapours"] == ""
        assert product["sds_section2_ghs"]["acute_toxicity_inhalation_dusts"] == ""
        assert product["sds_section2_ghs"]["acute_toxicity_inhalation_mists"] == ""
        assert product["sds_section2_ghs"]["skin_corrosion_irritation"] == ""
        assert product["sds_section2_ghs"]["serious_eye_damage_irritation"] == ""
        assert product["sds_section2_ghs"]["respiratory_sensitization"] == ""
        assert product["sds_section2_ghs"]["skin_sensitization"] == ""
        assert product["sds_section2_ghs"]["germ_cell_mutagenicity"] == ""
        assert product["sds_section2_ghs"]["carcinogenicity"] == ""
        assert product["sds_section2_ghs"]["aspiration_hazard"] == ""
        assert (
            product["sds_section2_ghs"]["hazardous_to_the_aquatic_environment_acute"]
            == ""
        )
        assert (
            product["sds_section2_ghs"][
                "hazardous_to_the_aquatic_environment_long_term"
            ]
            == ""
        )
        assert product["sds_section2_ghs"]["hazardous_to_the_ozone_layer"] == ""

        for section8 in product["sds_section8_jsoh_list"]:
            assert section8["category_concentration"] == "許容濃度の記載あり"
            assert section8["category_dust"] == "第1種粉塵"
            assert section8["category_dust_respirable"] == "吸引性粉塵・粉塵"
            assert section8["ppm"] == "100ppm"
            assert section8["amount"] == "10g<"
            assert section8["other"] == "コメント"
        assert len(product["sds_section8_dnel_dmel_list"]) == 1
        for section8 in product["sds_section8_dnel_dmel_list"]:
            assert section8["category_user"] == "作業者"
            assert section8["category_term"] == "Long-term"
            assert section8["category_dust_route"] == "経皮 / Dermal"
            assert section8["category_measurement"] == "Systemic"
            assert section8["ppm"] == "250ppm"
            assert section8["amount"] == "10mg<"
            assert section8["other"] == "その他"
        assert len(product["sds_section8_acgih_list"]) == 1
        for section8 in product["sds_section8_acgih_list"]:
            assert section8["category"] == "TLV-TWA"
            assert section8["ppm"] == "300ppm<"
            assert section8["amount"] == "10mg以下"
            assert section8["other"] == "コメント"
        for section15 in product["sds_section15_list"]:
            assert section15["law"] == "law"
            assert section15["regulation1"] == "regulation1"
            assert section15["regulation2"] == "regulation2"
            assert section15["regulation3"] == "regulation3"
            assert section15["regulation4"] == "regulation4"
            assert section15["regulation5"] == "regulation5"
            assert section15["applicable"] == True

    assert response["sds"]["sds_section14"]["un_number"] == "1294"


def test_get_company_sds_fail_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/{create_sds_analisys_completed.uuid}",  # noqa
        headers=other_company_user_token_headers,
    )

    assert r.status_code == 403


def test_get_company_sds_fail_from_other_company_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_other_company.uuid}/sdses/{create_sds_analisys_completed.uuid}",  # noqa
        headers=other_company_user_token_headers,
    )

    assert r.status_code == 400


def test_get_company_whitelist_ips(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_whitelist_ip,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    normal_user_token_headers["X-Forwarded-For"] = "127.0.0.1"
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/whitelist_ips",
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200

    response = r.json()

    assert response[0]["ip_address"] == create_whitelist_ip.ip_address


def test_get_company_whitelist_ips_fail(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_whitelist_ip,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    normal_user_token_headers["fastly-client-ip"] = "192.168.0.1"
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/whitelist_ips",
        headers=normal_user_token_headers,
    )

    assert r.status_code == 403


def test_create_company_whitelist_ip(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    normal_user_token_headers["X-Forwarded-For"] = "127.0.0.1"
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/whitelist_ips",
        json={"ip_address": "127.0.0.1"},
        headers=normal_user_token_headers,
    )
    assert 200 <= r.status_code < 300
    created_whitelist_ip = r.json()
    whitelist_ip = crud.whitelist_ip.get_by_company_id_and_ip_address(
        db=db,
        company_id=create_company.uuid,
        ip_address=created_whitelist_ip["ip_address"],
    )
    assert whitelist_ip
    assert whitelist_ip.ip_address == created_whitelist_ip["ip_address"]
    assert whitelist_ip.company_id == create_company.uuid


def test_create_company_whitelist_ip_fail_exist_ip(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_whitelist_ip,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    normal_user_token_headers["X-Forwarded-For"] = "127.0.0.1"
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/whitelist_ips",
        json={"ip_address": "127.0.0.1"},
        headers=normal_user_token_headers,
    )
    # 存在するIPアドレスを登録しようとした場合は400エラー
    assert r.status_code == 400


def test_create_company_whitelist_ip_fail_first_ip(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    normal_user_token_headers["fastly-client-ip"] = "127.0.0.1"
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/whitelist_ips",
        json={"ip_address": "192.168.0.1"},
        headers=normal_user_token_headers,
    )
    # 最初に登録するIPアドレスは現在のIPアドレスと一致していなければならない
    assert r.status_code == 400


def test_delete_company_whitelist_ip(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_whitelist_ip,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    normal_user_token_headers["X-Forwarded-For"] = "127.0.0.1"
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/whitelist_ips/{create_whitelist_ip.ip_address}",
        headers=normal_user_token_headers,
    )
    assert r.status_code == 200

    whitelist_ip = crud.whitelist_ip.get_by_company_id_and_ip_address(
        db=db, company_id=create_company.uuid, ip_address=create_whitelist_ip.ip_address
    )
    assert whitelist_ip is None


def test_delete_company_whitelist_ip_fail(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_whitelist_ip,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    normal_user_token_headers["X-Forwarded-For"] = "127.0.0.1"
    delete_ip_address = "192.168.0.1"
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/whitelist_ips/{delete_ip_address}",
        headers=normal_user_token_headers,
    )
    assert r.status_code == 400
