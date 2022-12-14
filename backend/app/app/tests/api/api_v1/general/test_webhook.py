import datetime
import re

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud
from app.core.config import settings
from app.tests.constant.regex import pattern_customer_id, pattern_uuid


def test_webhook_customer_subscription_updated_success(
    db: Session,
    client: TestClient,
    teardown_before_test,
    create_subscribed_free_company,
    create_user,
    mock_webhook_customer_subscription_updated_special_plan,
    mock_stripe_subscription_show_success,
    mock_stripe_subscription_schedule_show_success,
    mock_stripe_subscription_schedule_update_success,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/webhooks/subscription",
        json={},
    )
    updated_company = r.json()

    database_company = crud.company.get_by_uuid(
        db=db,
        uuid=create_subscribed_free_company.uuid,
    )
    if database_company is None:
        raise Exception

    assert 200 == r.status_code

    assert re.search(pattern_uuid, updated_company["uuid"]) is not None
    assert (
        re.search(
            pattern_customer_id,
            updated_company["customer_id"],
        )
        is not None
    )
    assert updated_company["name"] == database_company.name
    assert (
        datetime.datetime.strptime(updated_company["next_paid_at"], "%Y-%m-%dT%H:%M:%S")
        == database_company.next_paid_at
    )
    assert (
        datetime.datetime.strptime(updated_company["renewed_at"], "%Y-%m-%dT%H:%M:%S")
        == database_company.renewed_at
    )
    assert updated_company["deleted_at"] == database_company.deleted_at
    assert updated_company["plan_id"] == database_company.plan_id
    assert updated_company["subscription_id"] == database_company.subscription_id
