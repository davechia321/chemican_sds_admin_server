from datetime import datetime, timezone
from types import SimpleNamespace
import uuid

import pytest
from app import crud, schemas
from app.constant.enum import (
    PlanId,
    RoleId,
)
from app.tests.utils.utils import random_email
from app.core.config import settings

from fastapi.testclient import TestClient
from fastapi import status
from sqlalchemy.orm import Session


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_post_dynamic_lists_by_role_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
) -> None:
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId(role_id).to_okta_group_id()]],
            None,
            None,
        ),
    )

    data = {
        "name": "test",
        "company_id": create_company.uuid,
        "description": "test",
        "created_by": admin_uuid,
        "query": "SELECT * FROM sds;"
    }

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )

    assert r.status_code == expected_status

    if expected_status != status.HTTP_200_OK:
        return

    db_dynamic_list = crud.dynamic_list.get_by_id(db=db, id=r.json()["id"])
    if db_dynamic_list is None:
        assert False
    assert db_dynamic_list.name == data["name"]
    assert db_dynamic_list.description == data["description"]
    assert db_dynamic_list.created_by == data["created_by"]
    assert db_dynamic_list.query == data["query"]
    assert db_dynamic_list.company_id == data["company_id"]


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_put_dynamic_lists_by_role_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_dynamic_lists,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
) -> None:
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId(role_id).to_okta_group_id()]],
            None,
            None,
        ),
    )

    data = {
        "id": create_dynamic_lists.id,
        "name": "test_change",
        "company_id": create_company.uuid,
        "description": "test_change",
        "created_by": admin_uuid,
        "query": "SELECT * FROM sds;"
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists/{create_dynamic_lists.id}",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )

    assert r.status_code == expected_status

    if expected_status != status.HTTP_200_OK:
        return

    db_dynamic_list = crud.dynamic_list.get_by_id(db=db, id=r.json()["id"])
    if db_dynamic_list is None:
        assert False
    assert db_dynamic_list.name == data["name"]
    assert db_dynamic_list.description == data["description"]
    assert db_dynamic_list.created_by == data["created_by"]
    assert db_dynamic_list.query == data["query"]
    assert db_dynamic_list.company_id == data["company_id"]


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_delete_dynamic_lists_by_role_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_dynamic_lists,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
) -> None:
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId(role_id).to_okta_group_id()]],
            None,
            None,
        ),
    )
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists/{create_dynamic_lists.id}",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status

    if expected_status != status.HTTP_200_OK:
        return

    db_dynamic_list = crud.dynamic_list.get_by_id(
        db=db, id=create_dynamic_lists.id)
    assert db_dynamic_list is None


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_get_dynamic_lists_by_role_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_dynamic_lists,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
) -> None:
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )

    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId(role_id).to_okta_group_id()]],
            None,
            None,
        ),
    )

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/dynamic_lists?company_id={create_company.uuid}&limit=50&page=0",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert r.status_code == expected_status
    if expected_status != status.HTTP_200_OK:
        return

    assert r.json()["total"] == 1
    assert r.json()[
        "items"][0]["id"] == create_dynamic_lists.id
