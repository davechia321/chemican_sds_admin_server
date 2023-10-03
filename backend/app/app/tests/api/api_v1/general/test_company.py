import base64
import datetime
import re
import time
import uuid

import pytest
from app import crud
from app.constant.enum import PlanId, RoleId, StatusId
from app.core.config import settings
from app.models import (Company, Sds, SdsProduct, SdsSection3,
                        SdsSection3Material, SdsSection9, User)
from app.schemas.company import CompanyUpdate
from app.tests.constant.regex import pattern_customer_id, pattern_uuid
from app.tests.constant.seed import (customer_company_other_user_department,
                                     customer_company_other_user_email,
                                     customer_company_other_user_name,
                                     customer_company_other_user_phone,
                                     customer_company_other_user_position,
                                     customer_company_renewed_at,
                                     customer_company_sds_note,
                                     customer_company_sds_uuid,
                                     customer_company_subscription_id,
                                     customer_company_user_department,
                                     customer_company_user_phone,
                                     customer_company_user_position)
from app.tests.utils.utils import random_email, random_lower_string
from fastapi.testclient import TestClient
from google.cloud import storage
from sqlalchemy.orm import Session, joinedload, noload, subqueryload


def test_get_company_sdses_success_with_keyword_from_name_column(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_keyword_from_cas_number_column(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_keyword_from_chemical_name_column(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_keyword_from_filename_column(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_filename_material_name_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_filename_cas_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_filename_product_name_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_cas_material_name_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_cas_product_name_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_success_with_product_name_material_name_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_fail_with_double_keyword(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
    create_sds_assort,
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
    mock_slack_notification,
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
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_other_company.uuid}/users",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 403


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

    updated_company = crud.company.get_by_uuid(db=db, uuid=create_company.uuid,)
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
    mock_slack_notification,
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
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    crud.user.delete(
        db, email=create_company_other_user.email,
    )
    db.commit()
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
    mock_slack_notification,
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
    mock_slack_notification,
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

    updated_company = (
        db.query(Company).filter(Company.uuid == create_company.uuid).first()
    )

    assert 200 == r.status_code

    assert re.search(pattern_uuid, updated_company.uuid) is not None
    assert re.search(pattern_customer_id, updated_company.customer_id,) is not None
    assert updated_company.name == create_company.name
    assert updated_company.phone == create_company.phone
    assert updated_company.next_paid_at == datetime.datetime.fromtimestamp(1664005847)
    assert updated_company.plan_id == PlanId.FREE
    assert updated_company.deleted_at is None
    assert updated_company.subscription_id == customer_company_subscription_id
    assert updated_company.renewed_at == datetime.datetime.fromtimestamp(
        customer_company_renewed_at
    )


def test_create_company_user_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    mock_slack_notification,
    mock_send_email,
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
    assert user["is_active"] is False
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
    mock_slack_notification,
    mock_send_email,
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
    mock_slack_notification,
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

    updated_company = (
        db.query(Company).filter(Company.uuid == create_company.uuid).first()
    )

    assert 200 == r.status_code

    assert re.search(pattern_uuid, updated_company.uuid) is not None
    assert re.search(r"cus_[0-9a-zA-Z]{13}", updated_company.customer_id,) is not None
    assert updated_company.name == create_company.name
    assert updated_company.phone == create_company.phone
    assert updated_company.next_paid_at == datetime.datetime.fromtimestamp(1664005847)
    assert updated_company.plan_id == PlanId.FREE
    assert updated_company.deleted_at is None
    assert updated_company.subscription_id == customer_company_subscription_id
    assert updated_company.renewed_at == datetime.datetime.fromtimestamp(
        customer_company_renewed_at
    )


def test_create_company_subscription_schedule_fail_with_current_plan_standard(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    mock_slack_notification,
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
        db, db_obj=create_company, obj_in=obj_in_company,
    )
    db.commit()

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
    mock_slack_notification,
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
        db, db_obj=create_company, obj_in=obj_in_company,
    )
    db.commit()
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
    mock_slack_notification,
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
    mock_slack_notification,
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
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    data = {"plan_id": PlanId.STARTER}

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/subscription/schedule",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )

    assert r.status_code == 200

    company = crud.company.get_by_uuid(db=db, uuid=create_subscribed_free_company.uuid,)
    assert company is not None

    assert re.search(pattern_uuid, company.uuid,) is not None
    assert re.search(r"cus_[0-9a-zA-Z]{13}", company.customer_id,) is not None
    assert company.name == create_subscribed_free_company.name
    assert company.phone == create_subscribed_free_company.phone
    assert company.next_paid_at == company.next_paid_at
    assert company.plan_id == company.plan_id
    assert company.subscription_id == company.subscription_id
    assert company.renewed_at == company.renewed_at
    assert company.subscribed_at == company.subscribed_at
    assert company.deleted_at is None


def test_update_company_subscription_schedule_success_with_downgrade(
    client: TestClient,
    teardown_before_test,
    create_subscribed_starter_company,
    create_user,
    normal_user_token_headers,
    mock_stripe_subscription_show_success,
    mock_stripe_subscription_schedule_show_success,
    mock_stripe_subscription_schedule_update_success,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    # 初期データを修正(plan_idをSTARTERに変更)
    obj_in_company = CompanyUpdate(
        uuid=create_subscribed_starter_company.uuid,
        name=create_subscribed_starter_company.name,
        phone=create_subscribed_starter_company.phone,
        customer_id=create_subscribed_starter_company.customer_id,
        plan_id=PlanId.STARTER,
        next_paid_at=create_subscribed_starter_company.next_paid_at,
        subscription_id=create_subscribed_starter_company.subscription_id,
        renewed_at=create_subscribed_starter_company.renewed_at,
        subscribed_at=create_subscribed_starter_company.subscribed_at,
    )
    crud.company.update(
        db, db_obj=create_subscribed_starter_company, obj_in=obj_in_company,
    )
    db.commit()

    data = {"plan_id": PlanId.FREE}

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_starter_company.uuid}/subscription/schedule",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )
    res_company = r.json()

    assert r.status_code == 200

    company = crud.company.get_by_uuid(
        db=db, uuid=create_subscribed_starter_company.uuid,
    )
    assert company is not None

    assert re.search(pattern_uuid, company.uuid) is not None
    assert re.search(r"cus_[0-9a-zA-Z]{13}", company.customer_id,) is not None
    assert company.name == create_subscribed_starter_company.name
    assert company.phone == create_subscribed_starter_company.phone
    assert company.next_paid_at == company.next_paid_at  # noqa
    assert company.plan_id == company.plan_id
    assert company.subscription_id == company.subscription_id
    assert company.renewed_at == company.renewed_at  # noqa
    assert company.deleted_at is None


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
    mock_slack_notification,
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

    assert 200 == r.status_code

    updated_company = (
        db.query(Company)
        .filter(Company.uuid == create_subscribed_free_company.uuid)
        .first()
    )

    assert re.search(pattern_uuid, updated_company.uuid,) is not None
    assert re.search(pattern_customer_id, updated_company.customer_id,) is not None
    assert updated_company.name == create_subscribed_free_company.name
    assert updated_company.phone == create_subscribed_free_company.phone
    assert updated_company.uuid == create_subscribed_free_company.uuid
    assert updated_company.customer_id == create_subscribed_free_company.customer_id
    assert updated_company.plan_id == PlanId.FREE
    assert updated_company.subscription_id == ""
    assert updated_company.next_paid_at is None
    assert updated_company.renewed_at is None
    assert updated_company.deleted_at is not None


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

    updated_company = (
        db.query(Company)
        .filter(Company.uuid == create_subscribed_free_company.uuid)
        .first()
    )

    assert 200 == r.status_code

    assert re.search(pattern_uuid, updated_company.uuid,) is not None
    assert re.search(pattern_customer_id, updated_company.customer_id,) is not None
    assert updated_company.name == create_subscribed_free_company.name
    assert updated_company.phone == create_subscribed_free_company.phone
    assert updated_company.uuid == create_subscribed_free_company.uuid
    assert updated_company.customer_id == create_subscribed_free_company.customer_id
    assert updated_company.plan_id == PlanId.FREE
    assert updated_company.subscription_id == ""
    assert updated_company.next_paid_at is None
    assert updated_company.renewed_at is None
    assert updated_company.deleted_at is not None


def test_delete_company_fail_with_subscribed_special_company(
    client: TestClient,
    teardown_before_test,
    create_subscribed_business_company,
    create_user,
    normal_user_token_headers,
    mock_stripe_payment_methods_delete_success,
    mock_stripe_payment_methods_index_success,
    mock_stripe_subscription_delete_success,
    db: Session,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_business_company.uuid}",  # noqa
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
    mock_slack_notification,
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
            "replaced_name": filename,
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
    mock_slack_notification,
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
            "replaced_name": filename,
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
    mock_slack_notification,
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
            "replaced_name": filename,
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
    mock_slack_notification,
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
            "replaced_name": filename,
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
    create_subscribed_starter_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_starter_can_upload,
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_starter_company.uuid}/get_signed_url",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )
    assert r.status_code == 200


def test_post_sds_get_signed_url_fail_with_starter_and_over_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_starter_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_starter_cannot_upload,
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_starter_company.uuid}/get_signed_url",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 400


def test_post_sds_get_signed_url_success_with_business_and_pass_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_business_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_business_can_upload,
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_business_company.uuid}/get_signed_url",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 200


def test_post_sds_get_signed_url_fail_with_business_and_over_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_business_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_business_cannot_upload,
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_business_company.uuid}/get_signed_url",  # noqa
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
    mock_slack_notification,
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
            "replaced_name": filename,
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
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/sample_ja.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "sample_ja.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        resource_name = f"sds/{create_company.uuid}/{upload_filename}"

        storage_client = storage.Client()
        bucket_name = "sds-scan-dev"
        bucket = storage_client.bucket(bucket_name)

        file_path = "app/tests/files/sample_ja.pdf"
        blob = bucket.blob(resource_name)
        blob.upload_from_filename(file_path)

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

        assert r.status_code == 200

    sdses = crud.sds.get_sdses(
        db=db,
        company_id=create_company.uuid,
        has_product=True,
        has_section1=True,
        has_section2=True,
        has_section3=True,
        has_section8=True,
        has_section8_acgih=True,
        has_section8_jsoh=True,
        has_section8_dnel_dmel=True,
        has_section9=True,
        has_section14=True,
        has_section15=True,
        has_assistant_log=True,
        has_assistant_log_cross_check=True,
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )

    assert r.status_code == 200
    assert len(sdses) == 1
    for sds in sdses:
        assert sds.uuid == sds_uuid
        assert sds.name == filename
        assert sds.replaced_name == filename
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
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/sdses",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    sdses = crud.sds.get_sdses(
        db=db,
        company_id=create_subscribed_free_other_company.uuid,
        has_product=True,
        has_section1=True,
        has_section2=True,
        has_section3=True,
        has_section8=True,
        has_section8_acgih=True,
        has_section8_jsoh=True,
        has_section8_dnel_dmel=True,
        has_section9=True,
        has_section14=True,
        has_section15=True,
        has_assistant_log=True,
        has_assistant_log_cross_check=True,
        has_assistant_cannot_assort=True,
        has_sds_type=True,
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
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/sdses",  # noqa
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
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_company.uuid}/sdses",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 400


def test_analyze_sds_success_with_growth_and_pass_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_growth_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_growth_can_upload,
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_growth_company.uuid}/sdses",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 200


def test_analyze_sds_fail_with_growth_and_over_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_growth_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_growth_cannot_upload,
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_growth_company.uuid}/sdses",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 400


def test_analyze_sds_success_with_starter_and_pass_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_starter_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_starter_can_upload,
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_starter_company.uuid}/sdses",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 200


def test_analyze_sds_fail_with_starter_and_over_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_starter_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_starter_cannot_upload,
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_starter_company.uuid}/sdses",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 400


def test_analyze_sds_fail_with_password_error(
    client: TestClient,
    teardown_before_test,
    create_subscribed_enterprise_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_enterprise_can_upload,
    mock_slack_notification,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test_with_password.pdf", "rb") as f:
        sds_uuid = str(uuid.uuid4())
        filename = "test_with_password.pdf"
        timestamp = int(time.time())
        upload_filename = f"{timestamp}.{filename}"

        sds = {
            "sds_uuid": sds_uuid,
            "filename": filename,
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_enterprise_company.uuid}/sdses",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

        resource_name = (
            f"sds/{create_subscribed_enterprise_company.uuid}/{upload_filename}"
        )

        storage_client = storage.Client()
        bucket_name = "sds-scan-dev"
        bucket = storage_client.bucket(bucket_name)

        file_path = "app/tests/files/test_with_password.pdf"
        blob = bucket.blob(resource_name)
        blob.upload_from_filename(file_path)

        assert r.status_code == 200

    time.sleep(5)

    sdses = crud.sds.get_sdses(
        db=db,
        company_id=create_subscribed_enterprise_company.uuid,
        has_product=True,
        has_section1=True,
        has_section2=True,
        has_section3=True,
        has_section8=True,
        has_section8_acgih=True,
        has_section8_jsoh=True,
        has_section8_dnel_dmel=True,
        has_section9=True,
        has_section14=True,
        has_section15=True,
        has_assistant_log=True,
        has_assistant_log_cross_check=True,
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )

    assert r.status_code == 200
    assert len(sdses) == 0


def test_analyze_sds_success_with_business_and_pass_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_business_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_business_can_upload,
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_business_company.uuid}/sdses",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

        resource_name = (
            f"sds/{create_subscribed_business_company.uuid}/{upload_filename}"
        )

        storage_client = storage.Client()
        bucket_name = "sds-scan-dev"
        bucket = storage_client.bucket(bucket_name)

        file_path = "app/tests/files/test.pdf"
        blob = bucket.blob(resource_name)
        blob.upload_from_filename(file_path)

        assert r.status_code == 200


def test_analyze_sds_fail_with_business_and_over_maximum(
    client: TestClient,
    teardown_before_test,
    create_subscribed_business_company,
    create_user,
    normal_user_token_headers,
    mock_count_company_sdses_business_cannot_upload,
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_business_company.uuid}/sdses",  # noqa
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
    mock_slack_notification,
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
            "replaced_name": filename,
            "timestamp": timestamp,
            "upload_filename": upload_filename,
            "note": customer_company_sds_note,
        }

        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_enterprise_company.uuid}/sdses",  # noqa
            headers=normal_user_token_headers,
            json=[sds],
        )

    assert r.status_code == 200


def test_get_company_sds_data_success(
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
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sds/{customer_company_sds_uuid}/pdf",  # noqa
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
    create_sds_assort,
    normal_user_token_headers,
    mock_get_signed_url_success,
    mock_get_file_fail,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sds/{customer_company_sds_uuid}/pdf",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


def test_get_company_sds_data_fail_with_wrong_uuid(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    mock_get_signed_url_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sds/wrong_uuid/pdf",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


def test_get_company_sds_data_fail_with_request_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    mock_get_signed_url_success,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sds/{customer_company_sds_uuid}/pdf",  # noqa
        headers=other_company_user_token_headers,
    )
    r.json()

    assert r.status_code == 403


def test_get_company_sdses_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1
        assert sds["sds_products"][0]["sds_section2_label"] is None
        assert sds["sds_products"][0]["sds_section2_ghs"] is None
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

        assert sds["sds_section14"] is None


def test_get_company_sdses_success_without_assistant_log(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds["name"] == create_sds_assort.name
        assert sds["timestamp"] == create_sds_assort.timestamp
        assert sds["company_id"] == create_sds_assort.company_id
        assert sds[
            "published_at"
        ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
        assert sds["revised_at"] == create_sds_assort.revised_at.strftime(
            "%Y-%m-%d"
        )
        assert sds["uuid"] == create_sds_assort.uuid
        assert sds["updated_by"] == create_sds_assort.updated_by
        assert sds["status_id"] == create_sds_assort.status_id
        assert sds["note"] == create_sds_assort.note

        assert len(sds["assistant_logs"]) == 0
        assert len(sds["sds_products"]) == 1


def test_get_company_sdses_count_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
    create_sds_assort,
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
    create_sds_assort,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_assort.uuid]},
        headers=normal_user_token_headers,
    )

    sdses = db.query(Sds).filter(Sds.company_id == create_company.uuid).all()

    now = datetime.datetime.now()
    assert r.status_code == 200

    for sds in sdses:
        assert sds.id == create_sds_assort.id
        assert sds.uuid == create_sds_assort.uuid
        assert sds.name == create_sds_assort.name
        assert sds.replaced_name == create_sds_assort.replaced_name
        assert sds.timestamp == create_sds_assort.timestamp
        assert sds.company_id == create_sds_assort.company_id
        assert sds.updated_by == create_sds_assort.updated_by
        assert sds.published_at == create_sds_assort.published_at
        assert sds.revised_at == create_sds_assort.revised_at
        assert sds.note == create_sds_assort.note

        # deleted_atだけは更新されている
        assert sds.deleted_at == now
        assert sds.status_id == create_sds_assort.status_id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_success_with_cross_checking_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_second_check_done.uuid]},
        headers=normal_user_token_headers,
    )

    sdses = db.query(Sds).filter(Sds.company_id == create_company.uuid).all()

    now = datetime.datetime.now()
    assert r.status_code == 200

    for sds in sdses:
        assert sds.id == create_sds_second_check_done.id
        assert sds.uuid == create_sds_second_check_done.uuid
        assert sds.name == create_sds_second_check_done.name
        assert sds.timestamp == create_sds_second_check_done.timestamp
        assert sds.company_id == create_sds_second_check_done.company_id
        assert sds.updated_by == create_sds_second_check_done.updated_by
        assert sds.published_at == create_sds_second_check_done.published_at
        assert sds.revised_at == create_sds_second_check_done.revised_at
        assert sds.note == create_sds_second_check_done.note

        # deleted_atだけは更新されている
        assert sds.deleted_at == now

        assert sds.status_id == create_sds_second_check_done.status_id
        assert sds.timestamp == create_sds_second_check_done.timestamp
        assert sds.name == create_sds_second_check_done.name


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_fail_with_assistant_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_first_check_processing.uuid]},
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_fail_with_assistant_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_first_check_done.uuid]},
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_fail_with_cross_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_processing,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_second_check_processing.uuid]},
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

    sdses = db.query(Sds).filter(Sds.company_id == create_company.uuid).all()

    now = datetime.datetime.now()
    assert r.status_code == 200

    for sds in sdses:
        assert sds.id == create_sds_analisys_processed.id
        assert sds.uuid == create_sds_analisys_processed.uuid
        assert sds.name == create_sds_analisys_processed.name
        assert sds.replaced_name == create_sds_analisys_processed.replaced_name
        assert sds.timestamp == create_sds_analisys_processed.timestamp
        assert sds.company_id == create_sds_analisys_processed.company_id
        assert sds.updated_by == create_sds_analisys_processed.updated_by
        assert sds.published_at == create_sds_analisys_processed.published_at
        assert sds.revised_at == create_sds_analisys_processed.revised_at
        assert sds.note == create_sds_analisys_processed.note

        # deleted_atだけは更新されている
        assert sds.deleted_at == now

        assert sds.status_id == create_sds_analisys_processed.status_id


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

    sdses = db.query(Sds).filter(Sds.company_id == create_company.uuid).all()

    now = datetime.datetime.now()
    assert r.status_code == 200

    for sds in sdses:
        # deleted_atだけは更新されている
        assert sds.deleted_at == now


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_success_no_effect_to_other_company_sds(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    create_other_company_sds_assort_done,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_assort.uuid]},
        headers=normal_user_token_headers,
    )

    own_sdses = crud.sds.get_sdses(db, company_id=create_company.uuid, has_product=True)
    other_company_sdses = crud.sds.get_sdses(
        db, company_id=create_subscribed_free_other_company.uuid, has_product=True
    )

    now = datetime.datetime.now()
    assert r.status_code == 200

    for sds in own_sdses:
        assert sds.id == create_sds_assort.id
        assert sds.uuid == create_sds_assort.uuid
        assert sds.name == create_sds_assort.name
        assert sds.replaced_name == create_sds_assort.replaced_name
        assert sds.timestamp == create_sds_assort.timestamp
        assert sds.company_id == create_sds_assort.company_id
        assert sds.updated_by == create_sds_assort.updated_by
        assert sds.published_at == create_sds_assort.published_at
        assert sds.revised_at == create_sds_assort.revised_at
        assert sds.note == create_sds_assort.note
        assert sds.id == create_sds_assort.id
        assert sds.status_id == create_sds_assort.status_id
        assert sds.timestamp == create_sds_assort.timestamp
        assert sds.uuid == create_sds_assort.uuid

        assert len(sds.sds_products) == 1

        # deleted_atだけは更新されている
        assert sds.deleted_at == now

    for sds in other_company_sdses:
        assert sds.uuid == create_other_company_sds_assort_done.uuid
        assert sds.name == create_other_company_sds_assort_done.name
        assert sds.replaced_name == create_other_company_sds_assort_done.replaced_name
        assert sds.timestamp == create_other_company_sds_assort_done.timestamp
        assert sds.company_id == create_other_company_sds_assort_done.company_id
        assert sds.updated_by == create_other_company_sds_assort_done.updated_by
        assert (
            sds.published_at == create_other_company_sds_assort_done.published_at
        )
        assert sds.revised_at == create_other_company_sds_assort_done.revised_at
        assert sds.note == create_other_company_sds_assort_done.note

        # 他の企業のdeleted_atは更新されない
        assert sds.deleted_at is None

        assert sds.id == create_other_company_sds_assort_done.id
        assert sds.status_id == create_other_company_sds_assort_done.status_id
        assert sds.timestamp == create_other_company_sds_assort_done.timestamp
        assert len(sds.sds_products) == 1
        for product in sds.sds_products:
            assert (
                product.name
                == create_other_company_sds_assort_done.sds_products[0].name
            )
            assert (
                product.sds_id
                == create_other_company_sds_assort_done.sds_products[0].sds_id
            )


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_fail_request_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    create_other_company_sds_assort_done,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/delete",  # noqa
        data={"sds_uuid_list": [create_sds_assort.uuid]},
        headers=other_company_user_token_headers,
    )

    own_sdses = crud.sds.get_sdses(
        db=db, company_id=create_company.uuid, has_product=True
    )
    db.commit()

    assert r.status_code == 403

    # DBに影響が起きてないことをチェック
    for sds in own_sdses:
        assert sds.id == create_sds_assort.id
        assert sds.uuid == create_sds_assort.uuid
        assert sds.name == create_sds_assort.name
        assert sds.replaced_name == create_sds_assort.replaced_name
        assert sds.timestamp == create_sds_assort.timestamp
        assert sds.company_id == create_sds_assort.company_id
        assert sds.updated_by == create_sds_assort.updated_by
        assert sds.published_at == create_sds_assort.published_at
        assert sds.revised_at == create_sds_assort.revised_at
        assert sds.note == create_sds_assort.note

        # deleted_atは更新されない
        assert sds.deleted_at is None

        assert sds.status_id == create_sds_assort.status_id

    other_company_sdses = crud.sds.get_sdses(
        db=db, company_id=create_subscribed_free_other_company.uuid, has_product=True
    )
    db.commit()
    for sds in other_company_sdses:
        assert sds.uuid == create_other_company_sds_assort_done.uuid
        assert sds.name == create_other_company_sds_assort_done.name
        assert sds.replaced_name == create_other_company_sds_assort_done.replaced_name
        assert sds.timestamp == create_other_company_sds_assort_done.timestamp
        assert sds.company_id == create_other_company_sds_assort_done.company_id
        assert sds.updated_by == create_other_company_sds_assort_done.updated_by
        assert (
            sds.published_at == create_other_company_sds_assort_done.published_at
        )
        assert sds.revised_at == create_other_company_sds_assort_done.revised_at
        assert sds.note == create_other_company_sds_assort_done.note
        assert sds.status_id == create_other_company_sds_assort_done.status_id

        # 他の企業のdeleted_atは更新されない
        assert sds.deleted_at is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_fail_request_sds_uuid_list_is_empty(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds.id == create_sds_assort.id
        assert sds.uuid == create_sds_assort.uuid
        assert sds.name == create_sds_assort.name
        assert sds.replaced_name == create_sds_assort.replaced_name
        assert sds.timestamp == create_sds_assort.timestamp
        assert sds.company_id == create_sds_assort.company_id
        assert sds.updated_by == create_sds_assort.updated_by
        assert sds.published_at == create_sds_assort.published_at
        assert sds.revised_at == create_sds_assort.revised_at
        assert sds.note == create_sds_assort.note
        assert sds.status_id == create_sds_assort.status_id
        assert len(sds.sds_products) == 1

        # deleted_atは更新されない
        assert sds.deleted_at is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_company_sdses_fail_request_sds_uuid_list_is_None(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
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
        assert sds.id == create_sds_assort.id
        assert sds.uuid == create_sds_assort.uuid
        assert sds.name == create_sds_assort.name
        assert sds.replaced_name == create_sds_assort.replaced_name
        assert sds.timestamp == create_sds_assort.timestamp
        assert sds.company_id == create_sds_assort.company_id
        assert sds.updated_by == create_sds_assort.updated_by
        assert sds.published_at == create_sds_assort.published_at
        assert sds.revised_at == create_sds_assort.revised_at
        assert sds.note == create_sds_assort.note
        assert len(sds.sds_products) == 1

        # deleted_atは更新されない
        assert sds.deleted_at is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_company_sds_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "name": create_sds_second_check_done.replaced_name,
        "note": "test",
        "status_id": StatusId.PROCESSED,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": create_sds_second_check_done.sds_section14.id,
            "sds_id": create_sds_second_check_done.sds_section14.sds_id,
            "un_number": "1294|1295",
        },
        "updated_by": create_user.uuid,
        "sds_section8_list": [
            {
                "id": section8.id,
                "sds_id": section8.sds_id,
                "skin_protection": "あり",
                "deleted_at": None,
            }
            for section8 in create_sds_second_check_done.sds_section8_list
        ],
        "products": [
            {
                "id": product.id,
                "sds_id": product.sds_id,
                "name": "乾燥剤0",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": importer.id,
                        "sds_id": importer.sds_id,
                        "sds_product_id": product.id,
                        "name": f"山下多商事株式会社0{i}",
                        "phone": f"01223000010{i}",
                        "address": f"東京都千代田区中央1-1-0{i}",
                        "email": f"{i}@example.com",
                        "deleted_at": None,
                    }
                    for i, importer in enumerate(product.sds_section1_importers)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": manufacturer.id,
                        "sds_id": manufacturer.sds_id,
                        "sds_product_id": product.id,
                        "name": f"山下工業株式会社0{i}",
                        "phone": f"01201112220{i}",
                        "address": f"千葉県千葉市西区1-22-0{i}",
                        "email": f"{i}@example.com",
                        "deleted_at": None,
                    }
                    for i, manufacturer in enumerate(product.sds_section1_manufacturers)
                ],
                "sds_section2_label": {
                    "id": product.sds_section2_label.id,
                    "sds_id": product.sds_section2_label.sds_id,
                    "sds_product_id": product.id,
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
                    "deleted_at": None,
                },
                "sds_section2_ghs": {
                    "id": product.sds_section2_ghs.id,
                    "sds_id": product.sds_section2_ghs.sds_id,
                    "sds_product_id": product.id,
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
                    "deleted_at": None,
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "id": toxicity.id,
                        "sds_id": toxicity.sds_id,
                        "sds_product_id": product.id,
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_reproductive_toxicities
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_id": toxicity.sds_id,
                        "sds_product_id": product.id,
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_single_exposures
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_id": toxicity.sds_id,
                        "sds_product_id": product.id,
                        "text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_repeated_exposures
                ],
                "sds_section3": {
                    "id": product.sds_section3.id,
                    "sds_id": product.sds_section3.sds_id,
                    "sds_product_id": product.sds_section3.sds_product_id,
                    "composition": "単一製品",
                    "material_list": [
                        {
                            "id": material.id,
                            "sds_id": material.sds_id,
                            "sds_section3_id": material.sds_section3_id,
                            "material_name": f"生石灰0{i}",
                            "concentration": f"0{i}%",
                            "encs_number": f"190{i}",
                            "ishl_number": f"190{i}",
                            "concentration_inequarity_sign_min": "≦",
                            "concentration_inequarity_sign_max": "≦",
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": cas.id,
                                    "sds_id": cas.sds_id,
                                    "sds_section3_material_id": cas.sds_section3_material_id,
                                    "cas_number": f"12-00-0{j}",
                                    "deleted_at": None,
                                }
                                for j, cas in enumerate(material.cas_list)
                            ],
                        }
                        for i, material in enumerate(product.sds_section3.material_list)
                    ],
                },
                "sds_section8_acgih_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category": "TLV-TWA",
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_acgih_id": material.sds_section8_acgih_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_acgih_material_id": cas.sds_section8_acgih_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_acgih_list)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "その他",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_dnel_dmel_id": material.sds_section8_dnel_dmel_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_dnel_dmel_material_id": cas.sds_section8_dnel_dmel_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_dnel_dmel_list)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_jsoh_id": material.sds_section8_jsoh_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_jsoh_material_id": cas.sds_section8_jsoh_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_jsoh_list)
                ],
                "sds_section9_list": [
                    {
                        "id": section9.id,
                        "sds_id": section9.sds_id,
                        "sds_product_id": product.id,
                        "condition": f"粉末0{i}",
                        "flash_point": f"120{i}℃",
                        "physical_condition": f"粉末0{i}",
                        "form": f"粉末0{i}",
                        "measurement_method": f"COC0{i}",
                        "deleted_at": None,
                        "flash_point_list": [
                            {
                                "id": flash_point.id,
                                "sds_id": flash_point.sds_id,
                                "sds_section9_id": flash_point.sds_section9_id,
                                "flash_point": f"{i}{j}",
                                "flash_point_unit": f"{i}{j}",
                                "flash_point_min": j,
                                "flash_point_max": j,
                                "flash_point_inequarity_sign_min": f"{i}{j}",
                                "flash_point_inequarity_sign_max": f"{i}{j}",
                                "measurement_method": f"{i}{j}",
                            }
                            for j, flash_point in enumerate(section9.flash_point_list)
                        ],
                        "boiling_point_list": [
                            {
                                "id": boiling_point.id,
                                "sds_id": boiling_point.sds_id,
                                "sds_section9_id": boiling_point.sds_section9_id,
                                "boiling_point": f"{i}{j}",
                                "boiling_point_unit": f"{i}{j}",
                                "boiling_point_min": j,
                                "boiling_point_max": j,
                                "boiling_point_inequarity_sign_min": f"{i}{j}",
                                "boiling_point_inequarity_sign_max": f"{i}{j}",
                                "measurement_method": f"{i}{j}",
                            }
                            for j, boiling_point in enumerate(section9.boiling_point_list)
                        ],
                    }
                    for i, section9 in enumerate(product.sds_section9_list)
                ],
                "sds_section15_list": [
                    {
                        "id": section15.id,
                        "sds_id": section15.sds_id,
                        "sds_product_id": product.id,
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "applicable": True,
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section15_id": material.sds_section15_id,
                                "material_name": f"生石灰0{i}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section15_material_id": cas.sds_section15_material_id,
                                        "cas_number": f"{j}{j}{j}-{j}{j}{j}-{j}{j}{j}",
                                        "deleted_at": None,
                                    }
                                    for j, cas in enumerate(material.cas_list)
                                ],
                            }
                            for i, material in enumerate(section15.material_list)
                        ],
                    }
                    for section15 in product.sds_section15_list
                ],
            }
            for product in create_sds_second_check_done.sds_products
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/{create_sds_second_check_done.uuid}",  # noqa
        json=data,
        headers=normal_user_token_headers,
    )

    sds: Sds = (
        db.query(Sds)
        .filter(Sds.uuid == create_sds_second_check_done.uuid)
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
                subqueryload(SdsProduct.sds_section3).options(
                    subqueryload(SdsSection3.material_list).options(
                        subqueryload(SdsSection3Material.cas_list)
                    )
                )
            )
            .options(subqueryload(SdsProduct.sds_section9_list).options(
                subqueryload(SdsSection9.flash_point_list)
            ))
            .options(subqueryload(SdsProduct.sds_section1_manufacturers))
            .options(subqueryload(SdsProduct.sds_section1_importers))
            .options(subqueryload(SdsProduct.sds_section8_acgih_list))
            .options(subqueryload(SdsProduct.sds_section8_dnel_dmel_list))
            .options(subqueryload(SdsProduct.sds_section8_jsoh_list))
            .options(subqueryload(SdsProduct.sds_section15_list))
        )
        .options(subqueryload(Sds.sds_section8_list))
        .options(noload(Sds.sds_section9_list))
        .options(subqueryload(Sds.sds_section14))
        .first()
    )

    assert r.status_code == 200

    assert sds.id == create_sds_second_check_done.id
    assert sds.uuid == create_sds_second_check_done.uuid
    assert sds.name == create_sds_second_check_done.name
    assert sds.replaced_name == create_sds_second_check_done.replaced_name
    assert sds.timestamp == create_sds_second_check_done.timestamp
    assert sds.company_id == create_sds_second_check_done.company_id
    assert sds.updated_by == create_user.uuid
    assert sds.published_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.revised_at.strftime("%Y-%m-%d") == datetime.datetime.now().strftime(
        "%Y-%m-%d"
    )
    assert sds.note == data["note"]
    assert sds.deleted_at is None

    assert sds.status_id == data["status_id"]

    assert len(sds.sds_section8_list) == 1
    for section8 in sds.sds_section8_list:
        assert section8.skin_protection == "あり"

    assert len(sds.sds_products) == 1
    sds.sds_products.sort(key=lambda x: x.name)
    for i, product in enumerate(sds.sds_products):
        assert product.id == data["products"][i]["id"]
        assert product.name == f"乾燥剤{i}"

        assert (
            product.sds_section2_ghs.id == data["products"][i]["sds_section2_ghs"]["id"]
        )
        assert product.sds_section2_ghs.explosives == "不安定爆発物 / Unstable Explosive"
        assert product.sds_section2_ghs.flammable_gases == "区分1 / Category1"
        assert product.sds_section2_ghs.aerosols == "区分1 / Category1"
        assert product.sds_section2_ghs.oxidizing_gases == "区分1 / Category1"
        assert product.sds_section2_ghs.gases_under_pressure == "圧縮ガス / Compressed gas"
        assert product.sds_section2_ghs.flammable_liquids == "区分1 / Category1"
        assert product.sds_section2_ghs.flammable_solids == "区分1 / Category1"
        assert product.sds_section2_ghs.self_reactive == "タイプ A / TypeA"
        assert product.sds_section2_ghs.pyrophoric_liquids == "区分1 / Category1"
        assert product.sds_section2_ghs.pyrophoric_solids == "区分1 / Category1"
        assert product.sds_section2_ghs.self_heating == "区分1 / Category1"
        assert product.sds_section2_ghs.substances_and_mixtures == "区分1 / Category1"
        assert product.sds_section2_ghs.oxidizing_liquids == "区分1 / Category1"
        assert product.sds_section2_ghs.oxidizing_solids == "区分1 / Category1"
        assert product.sds_section2_ghs.organic_peroxides == "タイプ A / TypeA"
        assert product.sds_section2_ghs.corrosive_to_metals == "区分1 / Category1"
        assert product.sds_section2_ghs.desensitized_explosives == "区分1 / Category1"
        assert product.sds_section2_ghs.acute_toxicity_oral == "区分1 / Category1"
        assert product.sds_section2_ghs.acute_toxicity_dermal == "区分1 / Category1"
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_gases
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_vapours
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_dusts
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.acute_toxicity_inhalation_mists
            == "区分1 / Category1"
        )
        assert product.sds_section2_ghs.skin_corrosion_irritation == "区分1A / Category1A"
        assert (
            product.sds_section2_ghs.serious_eye_damage_irritation == "区分1 / Category1"
        )
        assert product.sds_section2_ghs.respiratory_sensitization == "区分1 / Category1"
        assert product.sds_section2_ghs.skin_sensitization == "区分1 / Category1"
        assert product.sds_section2_ghs.germ_cell_mutagenicity == "区分1A / Category1A"
        assert product.sds_section2_ghs.carcinogenicity == "区分1A / Category1A"
        assert product.sds_section2_ghs.aspiration_hazard == "区分1 / Category1"
        assert (
            product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
            == "区分1 / Category1"
        )
        assert (
            product.sds_section2_ghs.hazardous_to_the_ozone_layer == "区分1 / Category1"
        )
        assert len(product.sds_section1_importers) == 1
        product.sds_section1_importers.sort(key=lambda x: x.name)
        for j, importer in enumerate(product.sds_section1_importers):
            assert importer.id == data["products"][i]["sds_section1_importers"][j]["id"]
            assert importer.name == f"山下多商事株式会社{i}{j}"
            assert importer.address == f"東京都千代田区中央1-1-{i}{j}"
            assert importer.phone == f"0122300001{i}{j}"
            assert importer.email == f"{i}@example.com"

        assert len(product.sds_section1_manufacturers) == 1
        product.sds_section1_manufacturers.sort(key=lambda x: x.name)
        for j, manufacturer in enumerate(product.sds_section1_manufacturers):
            assert manufacturer.id == data["products"][i]["sds_section1_manufacturers"][j]["id"]
            assert manufacturer.name == f"山下工業株式会社{i}{j}"
            assert manufacturer.address == f"千葉県千葉市西区1-22-{i}{j}"
            assert manufacturer.phone == f"0120111222{i}{j}"
            assert manufacturer.email == f"{i}@example.com"

        assert (
            product.sds_section2_label.id
            == data["products"][i]["sds_section2_label"]["id"]
        )
        assert (
            product.sds_section2_label.bomb
            == data["products"][i]["sds_section2_label"]["bomb"]
        )
        assert (
            product.sds_section2_label.fire
            == data["products"][i]["sds_section2_label"]["fire"]
        )
        assert (
            product.sds_section2_label.fire_circle
            == data["products"][i]["sds_section2_label"]["fire_circle"]
        )
        assert (
            product.sds_section2_label.gas
            == data["products"][i]["sds_section2_label"]["gas"]
        )
        assert (
            product.sds_section2_label.corrosion
            == data["products"][i]["sds_section2_label"]["corrosion"]
        )
        assert (
            product.sds_section2_label.toxic
            == data["products"][i]["sds_section2_label"]["toxic"]
        )
        assert (
            product.sds_section2_label.exclamation
            == data["products"][i]["sds_section2_label"]["exclamation"]
        )
        assert (
            product.sds_section2_label.health
            == data["products"][i]["sds_section2_label"]["health"]
        )
        assert (
            product.sds_section2_label.environment
            == data["products"][i]["sds_section2_label"]["environment"]
        )
        assert (
            product.sds_section2_label.signal_words
            == data["products"][i]["sds_section2_label"]["signal_words"]
        )

        product.sds_section2_ghs_reproductive_toxicities.sort(key=lambda x: x.id)
        assert len(product.sds_section2_ghs_reproductive_toxicities) == 1
        assert (
            product.sds_section2_ghs_reproductive_toxicities[0].text
            == "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)"
        )

        assert len(product.sds_section2_ghs_toxicity_single_exposures) == 1
        assert (
            product.sds_section2_ghs_toxicity_single_exposures[0].text
            == "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)"
        )

        assert len(product.sds_section2_ghs_toxicity_repeated_exposures) == 1
        assert (
            product.sds_section2_ghs_toxicity_repeated_exposures[0].text
            == "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)"
        )

        assert len(product.sds_section3.material_list) == 1
        product.sds_section3.material_list.sort(key=lambda x: x.material_name)
        for j, section3 in enumerate(product.sds_section3.material_list):
            assert section3.id == data["products"][i]["sds_section3"]["material_list"][j]["id"]
            assert section3.material_name == f"生石灰{i}{j}"  # noqa
            assert section3.concentration == f"{i}{j}%"
            assert section3.encs_number == f"19{i}{j}"
            assert section3.ishl_number == f"19{i}{j}"
            assert section3.concentration_inequarity_sign_min == "≦"
            assert section3.concentration_inequarity_sign_max == "≦"
            assert section3.concentration_unit == "%"
            assert section3.concentration_min == 9.5
            assert section3.concentration_max == 80.5

            assert len(section3.cas_list) == 1
            section3.cas_list.sort(key=lambda x: x.cas_number)
            for k, cas in enumerate(section3.cas_list):
                assert cas.cas_number == f"12-{i}{j}-{j}{k}"

        assert len(product.sds_section8_acgih_list) == 1
        for j, section8 in enumerate(product.sds_section8_acgih_list):
            assert (
                section8.id == data["products"][i]["sds_section8_acgih_list"][j]["id"]
            )
            assert section8.category == "TLV-TWA"
            assert section8.concentration == j
            assert section8.concentration_note == f"{j}"
            assert section8.concentration_unit == f"{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{j}"
            assert section8.amount_unit == f"{j}"
            assert section8.other == "メモ"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert (
                    material.id
                    == data["products"][i]["sds_section8_acgih_list"][j][
                        "material_list"
                    ][k]["id"]
                )
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section8_dnel_dmel_list) == 1
        for j, section8 in enumerate(product.sds_section8_dnel_dmel_list):
            assert (
                section8.id
                == data["products"][i]["sds_section8_dnel_dmel_list"][j]["id"]
            )
            assert section8.category_user == "作業者"
            assert section8.category_term == "Long-term"
            assert section8.category_dust_route == "経皮 / Dermal"
            assert section8.category_measurement == "Systemic"
            assert section8.concentration == j
            assert section8.concentration_note == f"{j}"
            assert section8.concentration_unit == f"{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{j}"
            assert section8.amount_unit == f"{j}"
            assert section8.other == "その他"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert (
                    material.id
                    == data["products"][i]["sds_section8_dnel_dmel_list"][j][
                        "material_list"
                    ][k]["id"]
                )
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section8_jsoh_list) == 1
        for j, section8 in enumerate(product.sds_section8_jsoh_list):
            assert section8.id == data["products"][i]["sds_section8_jsoh_list"][j]["id"]
            assert section8.category_concentration == "許容濃度"
            assert section8.category_dust == "第1種粉塵"
            assert section8.category_dust_respirable == "吸入性粉塵・粉塵"
            assert section8.concentration == j
            assert section8.concentration_note == f"{j}"
            assert section8.concentration_unit == f"{j}"
            assert section8.amount == j
            assert section8.amount_note == f"{j}"
            assert section8.amount_unit == f"{j}"
            assert section8.other == "メモ"
            section8.material_list.sort(key=lambda x: x.material_name)
            for k, material in enumerate(section8.material_list):
                assert (
                    material.id
                    == data["products"][i]["sds_section8_dnel_dmel_list"][j][
                        "material_list"
                    ][k]["id"]
                )
                assert material.material_name == "生石灰00"
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "12-00-00"

        assert len(product.sds_section9_list) == 2
        product.sds_section9_list.sort(key=lambda x: x.condition)
        for j, section9 in enumerate(product.sds_section9_list):
            assert section9.id == data["products"][i]["sds_section9_list"][j]["id"]
            assert section9.condition == f"粉末{i}{j}"
            assert section9.flash_point == f"12{i}{j}℃"
            assert section9.physical_condition == f"粉末{i}{j}"
            assert section9.form == f"粉末{i}{j}"
            assert section9.measurement_method == f"COC{i}{j}"
            assert len(section9.flash_point_list) == 3
            section9.flash_point_list.sort(key=lambda x: x.flash_point)
            for k, flash_point in enumerate(section9.flash_point_list):
                assert flash_point.flash_point == f"{j}{k}"
                assert flash_point.flash_point_unit == f"{j}{k}"
                assert flash_point.flash_point_min == k
                assert flash_point.flash_point_max == k
                assert flash_point.flash_point_inequarity_sign_min == f"{j}{k}"
                assert flash_point.flash_point_inequarity_sign_max == f"{j}{k}"
                assert flash_point.measurement_method == f"{j}{k}"

        assert len(product.sds_section15_list) == 1
        for j, section15 in enumerate(product.sds_section15_list):
            assert section15.id == data["products"][i]["sds_section15_list"][j]["id"]
            assert section15.law == "化審法"
            assert section15.regulation1 == "regulation1"
            assert section15.regulation2 == "regulation2"
            assert section15.regulation3 == "regulation3"
            assert section15.regulation4 == "regulation4"
            assert section15.regulation5 == "regulation5"
            assert section15.applicable == True
            for k, material in enumerate(section15.material_list):
                assert material.material_name in ["生石灰00", "生石灰01"]
                for l, cas in enumerate(material.cas_list):
                    assert cas.cas_number == "000-000-000"
    assert sds.sds_section14.un_number == "1294|1295"
    assert sds.sds_section14.id == data["sds_section14"]["id"]


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_company_sds_fail_with_invalid_sds_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "name": create_sds_assort.name,
        "note": "test",
        "status_id": StatusId.FIRST_CHECK_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": create_sds_assort.sds_section14.id,
            "sds_id": create_sds_assort.sds_section14.sds_id,
            "un_number": "1294|1295",
        },
        "updated_by": create_user.uuid,
        "sds_section8_list": [
            {
                "id": section8.id,
                "sds_id": section8.sds_id,
                "skin_protection": "あり",
                "deleted_at": None,
            }
            for section8 in create_sds_assort.sds_section8_list
        ],
        "products": [
            {
                "id": product.id,
                "sds_id": product.sds_id,
                "name": "乾燥剤0",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": importer.id,
                        "sds_id": importer.sds_id,
                        "sds_product_id": product.id,
                        "name": f"山下多商事株式会社0{i}",
                        "phone": f"01223000010{i}",
                        "address": f"東京都千代田区中央1-1-0{i}",
                        "email": f"{i}@example.com",
                        "deleted_at": None,
                    }
                    for i, importer in enumerate(product.sds_section1_importers)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": manufacturer.id,
                        "sds_id": manufacturer.sds_id,
                        "sds_product_id": product.id,
                        "name": f"山下工業株式会社0{i}",
                        "phone": f"01201112220{i}",
                        "address": f"千葉県千葉市西区1-22-0{i}",
                        "email": f"{i}@example.com",
                        "deleted_at": None,
                    }
                    for i, manufacturer in enumerate(product.sds_section1_manufacturers)
                ],
                "sds_section2_label": {
                    "id": product.sds_section2_label.id,
                    "sds_id": product.sds_section2_label.sds_id,
                    "sds_product_id": product.id,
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
                    "deleted_at": None,
                },
                "sds_section2_ghs": {
                    "id": product.sds_section2_ghs.id,
                    "sds_id": product.sds_section2_ghs.sds_id,
                    "sds_product_id": product.id,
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
                    "deleted_at": None,
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "id": toxicity.id,
                        "sds_id": toxicity.sds_id,
                        "sds_product_id": product.id,
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_reproductive_toxicities
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_id": toxicity.sds_id,
                        "sds_product_id": product.id,
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_single_exposures
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_id": toxicity.sds_id,
                        "sds_product_id": product.id,
                        "text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_repeated_exposures
                ],
                "sds_section3": {
                    "id": product.sds_section3.id,
                    "sds_id": product.sds_section3.sds_id,
                    "sds_product_id": product.sds_section3.sds_product_id,
                    "composition": "単一製品",
                    "material_list": [
                        {
                            "id": material.id,
                            "sds_id": material.sds_id,
                            "sds_section3_id": material.sds_section3_id,
                            "material_name": f"生石灰0{i}",
                            "concentration": f"0{i}%",
                            "encs_number": f"190{i}",
                            "ishl_number": f"190{i}",
                            "concentration_inequarity_sign_min": "≦",
                            "concentration_inequarity_sign_max": "≦",
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": cas.id,
                                    "sds_id": cas.sds_id,
                                    "sds_section3_material_id": cas.sds_section3_material_id,
                                    "cas_number": f"12-00-0{j}",
                                    "deleted_at": None,
                                }
                                for j, cas in enumerate(material.cas_list)
                            ],
                        }
                        for i, material in enumerate(product.sds_section3.material_list)
                    ],
                },
                "sds_section8_acgih_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category": "TLV-TWA",
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_acgih_id": material.sds_section8_acgih_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_acgih_material_id": cas.sds_section8_acgih_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_acgih_list)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "その他",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_dnel_dmel_id": material.sds_section8_dnel_dmel_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_dnel_dmel_material_id": cas.sds_section8_dnel_dmel_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_dnel_dmel_list)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_jsoh_id": material.sds_section8_jsoh_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_jsoh_material_id": cas.sds_section8_jsoh_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_jsoh_list)
                ],
                "sds_section9_list": [
                    {
                        "id": section9.id,
                        "sds_id": section9.sds_id,
                        "sds_product_id": product.id,
                        "condition": f"粉末0{i}",
                        "flash_point": f"120{i}℃",
                        "physical_condition": f"粉末0{i}",
                        "form": f"粉末0{i}",
                        "measurement_method": f"COC0{i}",
                        "deleted_at": None,
                        "flash_point_list": [
                            {
                                "id": 0,
                                "sds_id": product.sds_id,
                                "sds_section9_id": 0,
                                "flash_point": f"{i}{j}",
                                "flash_point_unit": f"{i}{j}",
                                "flash_point_min": j,
                                "flash_point_max": j,
                                "flash_point_inequarity_sign_min": f"{i}{j}",
                                "flash_point_inequarity_sign_max": f"{i}{j}",
                                "measurement_method": f"{i}{j}",
                            }
                            for j in range(3)
                        ],
                        "boiling_point_list": [
                            {
                                "id": 0,
                                "sds_id": product.sds_id,
                                "sds_section9_id": 0,
                                "boiling_point": f"{i}{j}",
                                "boiling_point_unit": f"{i}{j}",
                                "boiling_point_min": j,
                                "boiling_point_max": j,
                                "boiling_point_inequarity_sign_min": f"{i}{j}",
                                "boiling_point_inequarity_sign_max": f"{i}{j}",
                                "measurement_method": f"{i}{j}",
                            }
                            for j in range(3)
                        ],
                    }
                    for i, section9 in enumerate(product.sds_section9_list)
                ],
                "sds_section15_list": [
                    {
                        "id": section15.id,
                        "sds_id": section15.sds_id,
                        "sds_product_id": product.id,
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "deleted_at": None,
                        "applicable": True,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section15_id": material.sds_section15_id,
                                "material_name": f"生石灰0{i}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section15_material_id": cas.sds_section15_material_id,
                                        "cas_number": f"{j}{j}{j}-{j}{j}{j}-{j}{j}{j}",
                                        "deleted_at": None,
                                    }
                                    for j, cas in enumerate(material.cas_list)
                                ],
                            }
                            for i, material in enumerate(section15.material_list)
                        ],
                    }
                    for section15 in product.sds_section15_list
                ],
            }
            for product in create_sds_assort.sds_products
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
    create_sds_assort,
    normal_user_token_headers,
    create_subscribed_free_other_company,
    create_other_company_user,
    create_other_company_sds_assort_done,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "name": create_sds_assort.replaced_name,
        "note": "test",
        "status_id": StatusId.FIRST_CHECK_DONE,
        "product_name": "商品名",
        "published_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "revised_at": datetime.datetime.now().strftime("%Y-%m-%d"),
        "sds_section14": {
            "id": create_sds_assort.sds_section14.id,
            "sds_id": create_sds_assort.sds_section14.sds_id,
            "un_number": "1294|1295",
        },
        "updated_by": create_user.uuid,
        "sds_section8_list": [
            {
                "id": section8.id,
                "sds_id": section8.sds_id,
                "skin_protection": "あり",
                "deleted_at": None,
            }
            for section8 in create_sds_assort.sds_section8_list
        ],
        "products": [
            {
                "id": product.id,
                "sds_id": product.sds_id,
                "name": "乾燥剤0",
                "deleted_at": None,
                "sds_section1_importers": [
                    {
                        "id": importer.id,
                        "sds_id": importer.sds_id,
                        "sds_product_id": product.id,
                        "name": f"山下多商事株式会社0{i}",
                        "phone": f"01223000010{i}",
                        "address": f"東京都千代田区中央1-1-0{i}",
                        "email": f"{i}@example.com",
                        "deleted_at": None,
                    }
                    for i, importer in enumerate(product.sds_section1_importers)
                ],
                "sds_section1_manufacturers": [
                    {
                        "id": manufacturer.id,
                        "sds_id": manufacturer.sds_id,
                        "sds_product_id": product.id,
                        "name": f"山下工業株式会社0{i}",
                        "phone": f"01201112220{i}",
                        "address": f"千葉県千葉市西区1-22-0{i}",
                        "email": f"{i}@example.com",
                        "deleted_at": None,
                    }
                    for i, manufacturer in enumerate(product.sds_section1_manufacturers)
                ],
                "sds_section2_label": {
                    "id": product.sds_section2_label.id,
                    "sds_id": product.sds_section2_label.sds_id,
                    "sds_product_id": product.id,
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
                    "deleted_at": None,
                },
                "sds_section2_ghs": {
                    "id": product.sds_section2_ghs.id,
                    "sds_id": product.sds_section2_ghs.sds_id,
                    "sds_product_id": product.id,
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
                    "deleted_at": None,
                },
                "sds_section2_ghs_reproductive_toxicities": [
                    {
                        "id": toxicity.id,
                        "sds_id": toxicity.sds_id,
                        "sds_product_id": product.id,
                        "text": "区分1B / Category1B(発生への影響 / Developmental Effects|骨化遅延 / Ossification Delay|体重減少 / Weight Loss)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_reproductive_toxicities
                ],
                "sds_section2_ghs_toxicity_single_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_id": toxicity.sds_id,
                        "sds_product_id": product.id,
                        "text": "区分2 / Category2(呼吸器系 / Respiratory System|全身毒性 / Systemic Toxicity)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_single_exposures
                ],
                "sds_section2_ghs_toxicity_repeated_exposures": [
                    {
                        "id": toxicity.id,
                        "sds_id": toxicity.sds_id,
                        "sds_product_id": product.id,
                        "text": "区分1 / Category1(気道刺激性 / Respiratory Tract Irritation)",
                        "deleted_at": None,
                    }
                    for toxicity in product.sds_section2_ghs_toxicity_repeated_exposures
                ],
                "sds_section3": {
                    "id": product.sds_section3.id,
                    "sds_id": product.sds_section3.sds_id,
                    "sds_product_id": product.sds_section3.sds_product_id,
                    "composition": "単一製品",
                    "material_list": [
                        {
                            "id": material.id,
                            "sds_id": material.sds_id,
                            "sds_section3_id": material.sds_section3_id,
                            "material_name": f"生石灰0{i}",
                            "concentration": f"0{i}%",
                            "encs_number": f"190{i}",
                            "ishl_number": f"190{i}",
                            "concentration_inequarity_sign_min": "≦",
                            "concentration_inequarity_sign_max": "≦",
                            "concentration_unit": "%",
                            "concentration_min": 9.5,
                            "concentration_max": 80.5,
                            "deleted_at": None,
                            "cas_list": [
                                {
                                    "id": cas.id,
                                    "sds_id": cas.sds_id,
                                    "sds_section3_material_id": cas.sds_section3_material_id,
                                    "cas_number": f"12-00-0{j}",
                                    "deleted_at": None,
                                }
                                for j, cas in enumerate(material.cas_list)
                            ],
                        }
                        for i, material in enumerate(product.sds_section3.material_list)
                    ],
                },
                "sds_section8_acgih_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category": "TLV-TWA",
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_acgih_id": material.sds_section8_acgih_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_acgih_material_id": cas.sds_section8_acgih_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_acgih_list)
                ],
                "sds_section8_dnel_dmel_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category_user": "作業者",
                        "category_term": "Long-term",
                        "category_dust_route": "経皮 / Dermal",
                        "category_measurement": "Systemic",
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "その他",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_dnel_dmel_id": material.sds_section8_dnel_dmel_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_dnel_dmel_material_id": cas.sds_section8_dnel_dmel_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_dnel_dmel_list)
                ],
                "sds_section8_jsoh_list": [
                    {
                        "id": section8.id,
                        "sds_id": section8.sds_id,
                        "sds_product_id": product.id,
                        "category_concentration": "許容濃度",
                        "category_dust": "第1種粉塵",
                        "category_dust_respirable": "吸入性粉塵・粉塵",
                        "concentration": j,
                        "concentration_note": f"{j}",
                        "concentration_unit": f"{j}",
                        "amount": j,
                        "amount_note": f"{j}",
                        "amount_unit": f"{j}",
                        "other": "メモ",
                        "deleted_at": None,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section8_jsoh_id": material.sds_section8_jsoh_id,
                                "material_name": "生石灰00",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section8_jsoh_material_id": cas.sds_section8_jsoh_material_id,
                                        "cas_number": "12-00-00",
                                        "deleted_at": None,
                                    }
                                    for cas in material.cas_list
                                ],
                            }
                            for material in section8.material_list
                        ],
                    }
                    for j, section8 in enumerate(product.sds_section8_jsoh_list)
                ],
                "sds_section9_list": [
                    {
                        "id": section9.id,
                        "sds_id": section9.sds_id,
                        "sds_product_id": product.id,
                        "condition": f"粉末0{i}",
                        "flash_point": f"120{i}℃",
                        "physical_condition": f"粉末0{i}",
                        "form": f"粉末0{i}",
                        "measurement_method": f"COC0{i}",
                        "deleted_at": None,
                        "flash_point_list": [
                            {
                                "id": 0,
                                "sds_id": product.sds_id,
                                "sds_section9_id": 0,
                                "flash_point": f"{i}{j}",
                                "flash_point_unit": f"{i}{j}",
                                "flash_point_min": j,
                                "flash_point_max": j,
                                "flash_point_inequarity_sign_min": f"{i}{j}",
                                "flash_point_inequarity_sign_max": f"{i}{j}",
                                "measurement_method": f"{i}{j}",
                            }
                            for j in range(3)
                        ],
                        "boiling_point_list": [
                            {
                                "id": 0,
                                "sds_id": product.sds_id,
                                "sds_section9_id": 0,
                                "boiling_point": f"{i}{j}",
                                "boiling_point_unit": f"{i}{j}",
                                "boiling_point_min": j,
                                "boiling_point_max": j,
                                "boiling_point_inequarity_sign_min": f"{i}{j}",
                                "boiling_point_inequarity_sign_max": f"{i}{j}",
                                "measurement_method": f"{i}{j}",
                            }
                            for j in range(3)
                        ],
                    }
                    for i, section9 in enumerate(product.sds_section9_list)
                ],
                "sds_section15_list": [
                    {
                        "id": section15.id,
                        "sds_id": section15.sds_id,
                        "sds_product_id": product.id,
                        "law": "化審法",
                        "regulation1": "regulation1",
                        "regulation2": "regulation2",
                        "regulation3": "regulation3",
                        "regulation4": "regulation4",
                        "regulation5": "regulation5",
                        "deleted_at": None,
                        "applicable": True,
                        "material_list": [
                            {
                                "id": material.id,
                                "sds_id": material.sds_id,
                                "sds_section15_id": material.sds_section15_id,
                                "material_name": f"生石灰0{i}",
                                "deleted_at": None,
                                "cas_list": [
                                    {
                                        "id": cas.id,
                                        "sds_id": cas.sds_id,
                                        "sds_section15_material_id": cas.sds_section15_material_id,
                                        "cas_number": f"{j}{j}{j}-{j}{j}{j}-{j}{j}{j}",
                                        "deleted_at": None,
                                    }
                                    for j, cas in enumerate(material.cas_list)
                                ],
                            }
                            for i, material in enumerate(section15.material_list)
                        ],
                    }
                    for section15 in product.sds_section15_list
                ],
            }
            for product in create_sds_assort.sds_products
        ],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/{create_sds_assort.uuid}",  # noqa
        json=data,
        headers=other_company_user_token_headers,
    )

    assert r.status_code == 403


def test_get_company_sds_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/{create_sds_assort.uuid}",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200

    assert response["sds"]["name"] == create_sds_assort.name
    assert response["sds"]["timestamp"] == create_sds_assort.timestamp
    assert response["sds"]["company_id"] == create_sds_assort.company_id
    assert response["sds"][
        "published_at"
    ] == create_sds_assort.published_at.strftime("%Y-%m-%d")
    assert response["sds"][
        "revised_at"
    ] == create_sds_assort.revised_at.strftime("%Y-%m-%d")
    assert response["sds"]["uuid"] == create_sds_assort.uuid
    assert response["sds"]["updated_by"] == create_sds_assort.updated_by
    assert response["sds"]["status_id"] == create_sds_assort.status_id
    assert response["sds"]["note"] == create_sds_assort.note

    assert len(response["sds"]["assistant_logs"]) == 0
    assert len(response["sds"]["sds_section8_list"]) == 1
    for section8 in response["sds"]["sds_section8_list"]:
        assert section8["skin_protection"] == "あり"
    assert len(response["sds"]["sds_products"]) == 1
    for product in response["sds"]["sds_products"]:
        assert len(product["sds_section8_jsoh_list"]) == 1
        assert len(product["sds_section2_ghs_reproductive_toxicities"]) == 1
        assert len(product["sds_section2_ghs_toxicity_repeated_exposures"]) == 1
        assert len(product["sds_section2_ghs_toxicity_single_exposures"]) == 1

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

        for section3 in product["sds_section3"]["material_list"]:
            assert section3["concentration_inequarity_sign_min"] == "<"
            assert section3["concentration_inequarity_sign_max"] == "<"
            assert section3["concentration_unit"] == "%"
            assert section3["concentration_min"] == 2.5
            assert section3["concentration_max"] == 90.5

        for j, section8 in enumerate(product["sds_section8_jsoh_list"]):
            assert section8["category_concentration"] == "許容濃度の記載あり"
            assert section8["category_dust"] == "第1種粉塵"
            assert section8["category_dust_respirable"] == "吸引性粉塵・粉塵"
            assert section8["concentration"] == 200
            assert section8["concentration_note"] == "許容濃度の記載あり"
            assert section8["concentration_unit"] == "ppm"
            assert section8["amount"] == 20
            assert section8["amount_note"] == "許容濃度の記載あり"
            assert section8["amount_unit"] == "mg/m3"
            assert section8["other"] == "コメント"
        assert len(product["sds_section8_dnel_dmel_list"]) == 1
        for j, section8 in enumerate(product["sds_section8_dnel_dmel_list"]):
            assert section8["category_user"] == "作業者"
            assert section8["category_term"] == "Long-term"
            assert section8["category_dust_route"] == "経皮 / Dermal"
            assert section8["category_measurement"] == "Systemic"
            assert section8["concentration"] == 200
            assert section8["concentration_note"] == "許容濃度の記載あり"
            assert section8["concentration_unit"] == "ppm"
            assert section8["amount"] == 20
            assert section8["amount_note"] == "許容濃度の記載あり"
            assert section8["amount_unit"] == "mg/m3"
            assert section8["other"] == "その他"
        assert len(product["sds_section8_acgih_list"]) == 1
        for j, section8 in enumerate(product["sds_section8_acgih_list"]):
            assert section8["category"] == "TLV-TWA"
            assert section8["concentration"] == 200
            assert section8["concentration_note"] == "許容濃度の記載あり"
            assert section8["concentration_unit"] == "ppm"
            assert section8["amount"] == 20
            assert section8["amount_note"] == "許容濃度の記載あり"
            assert section8["amount_unit"] == "mg/m3"
            assert section8["other"] == "コメント"
        for j, section9 in enumerate(product["sds_section9_list"]):
            assert len(section9["flash_point_list"]) == 3
            section9["flash_point_list"].sort(key=lambda x: x["flash_point"])
            for k, flash_point in enumerate(section9["flash_point_list"]):
                assert flash_point["flash_point"] == f"{k}"
                assert flash_point["flash_point_unit"] == f"{k}"
                assert flash_point["flash_point_min"] == k
                assert flash_point["flash_point_max"] == k
                assert flash_point["flash_point_inequarity_sign_min"] == f"{k}"
                assert flash_point["flash_point_inequarity_sign_max"] == f"{k}"
                assert flash_point["measurement_method"] == f"{k}"

        for section15 in product["sds_section15_list"]:
            assert section15["law"] == "law"
            assert section15["regulation1"] == "regulation1"
            assert section15["regulation2"] == "regulation2"
            assert section15["regulation3"] == "regulation3"
            assert section15["regulation4"] == "regulation4"
            assert section15["regulation5"] == "regulation5"
            assert section15["applicable"] is True

    assert response["sds"]["sds_section14"]["un_number"] == "1294"


def test_get_company_sds_fail_from_other_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses/{create_sds_assort.uuid}",  # noqa
        headers=other_company_user_token_headers,
    )

    assert r.status_code == 403


def test_get_company_sds_fail_from_other_company_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_subscribed_free_other_company.uuid}/sdses/{create_sds_assort.uuid}",  # noqa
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
