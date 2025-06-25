from datetime import datetime, timezone
from types import SimpleNamespace
import pytest
import uuid

from app import crud, schemas
from app.constant.enum import PlanId, RoleId, OktaGroupId
from app.core.config import settings
from app.tests.utils.utils import random_email
from app.tests.constant.seed import (
    assistant_user_department,
    assistant_user_phone,
    assistant_user_position,
    super_user_phone,
    super_user_position,
)

from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["okta_group_id", "expected_status"],
    [
        pytest.param(OktaGroupId.ADMIN.id_list,
                     status.HTTP_200_OK, id="success"),
        pytest.param(OktaGroupId.SUPERVISOR.id_list,
                     status.HTTP_403_FORBIDDEN, id="success"),
        pytest.param(OktaGroupId.MANAGER.id_list,
                     status.HTTP_403_FORBIDDEN, id="success"),
        pytest.param(OktaGroupId.ASSISTANT.id_list,
                     status.HTTP_403_FORBIDDEN, id="success"),
        pytest.param([], status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_get_users_by_role_id(
    client: TestClient,
    teardown_before_test,
    db: Session,
    create_company,
    create_user,
    teardown,
    okta_group_id,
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
    user_in = schemas.AdminUserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password="11aaAA!!",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.USER_ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.admin_user.create(db, obj_in=user_in)  # noqa: F841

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
            [*[SimpleNamespace(**dict(id=id)) for id in okta_group_id],],
            None,
            None,
        ),
    )

    db.commit()
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users?limit=50&page=0",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["okta_group_id", "expected_status"],
    [
        pytest.param(OktaGroupId.ADMIN.id_list,
                     status.HTTP_200_OK, id="success"),
        pytest.param(OktaGroupId.SUPERVISOR.id_list,
                     status.HTTP_403_FORBIDDEN, id="success"),
        pytest.param(OktaGroupId.MANAGER.id_list,
                     status.HTTP_403_FORBIDDEN, id="success"),
        pytest.param(OktaGroupId.ASSISTANT.id_list,
                     status.HTTP_403_FORBIDDEN, id="success"),
        pytest.param([], status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_create_user_by_role_id(
    client: TestClient,
    teardown_before_test,
    db: Session,
    create_company,
    create_user,
    teardown,
    okta_group_id,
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
    user_in = schemas.AdminUserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password="11aaAA!!",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.USER_ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.admin_user.create(db, obj_in=user_in)  # noqa: F841

    company_uuid = str(uuid.uuid4())
    company_in = schemas.CompanyCreate(
        name="株式会社顧客",
        customer_id="",
        phone="03-1111-1111",
        uuid=company_uuid,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841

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
            [*[SimpleNamespace(**dict(id=id)) for id in okta_group_id],],
            None,
            None,
        ),
    )
    mocker.patch('app.core.auth.create_clerk_user',
                 return_value={'status': 'success'})

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json={
            "email": "f-oda+fromassistant@good-mgr.com",
            "password": "11AAaa!!",
            "first_name": "テスト太郎",
            "last_name": "テスト太郎",
            "middle_name": "テスト太郎",
            "company_id": company_uuid,
            "role_id": RoleId.USER_ADMIN,
            "department": assistant_user_department,
            "position": assistant_user_position,
            "phone": assistant_user_phone,
            "locale": "en-US",
        },
    )
    assert r.status_code == expected_status
    if r.status_code == status.HTTP_200_OK:  # Only check user details on success
        user = crud.user.get_by_email(
            db, email="f-oda+fromassistant@good-mgr.com")
        # specifically testing locale since this field was added later
        assert user is not None
        assert user.locale == "en-US"


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["okta_group_id", "expected_status"],
    [
        pytest.param(OktaGroupId.ADMIN.id_list,
                     status.HTTP_200_OK, id="success"),
        pytest.param(OktaGroupId.SUPERVISOR.id_list,
                     status.HTTP_403_FORBIDDEN, id="success"),
        pytest.param(OktaGroupId.MANAGER.id_list,
                     status.HTTP_403_FORBIDDEN, id="success"),
        pytest.param(OktaGroupId.ASSISTANT.id_list,
                     status.HTTP_403_FORBIDDEN, id="success"),
        pytest.param([], status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_update_user_by_role_id(
    client: TestClient,
    teardown_before_test,
    db: Session,
    create_company,
    create_departments,
    create_user,
    teardown,
    okta_group_id,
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
    user_in = schemas.AdminUserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password="11aaAA!!",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.USER_ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.admin_user.create(db, obj_in=user_in)  # noqa: F841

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
            [*[SimpleNamespace(**dict(id=id)) for id in okta_group_id],],
            None,
            None,
        ),
    )
    mocker.patch('app.core.auth.update_clerk_user_password',
                 return_value={})

    data = {
        "email": "f-oda+update@good-mgr.com",
        "first_name": "テスト太郎",
        "last_name": "テスト太郎",
        "middle_name": "テスト太郎",
        "company_id": create_user.company_id,
        "departments": [create_departments[1].uuid],
        "role_id": int(RoleId.USER_VIEWER),
        "position": super_user_position,
        "phone": super_user_phone,
        "locale": "en-US",
    }

    user = crud.user.get_by_uuid(db, uuid=create_user.uuid)
    assert user is not None
    # specifically testing locale since this field was added later (default should be ja-JP)
    assert user.locale == "ja-JP"

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users/{create_user.uuid}",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == expected_status
    if r.status_code == status.HTTP_200_OK:
        user = crud.user.get_by_uuid(db, uuid=create_user.uuid)
        db.commit()

        assert user is not None
        assert user.company_id == data["company_id"]
        assert user.first_name == data["first_name"]
        assert user.last_name == data["last_name"]
        assert user.middle_name == data["middle_name"]
        assert user.email == data["email"]
        assert user.role_id == data["role_id"]
        assert user.deleted_at is None
        assert user.departments[0].uuid == create_departments[1].uuid
        assert user.departments[0].name == create_departments[1].name
        assert user.position == super_user_position
        assert user.phone == super_user_phone
        assert user.locale == "en-US"


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["okta_group_id", "expected_status"],
    [
        pytest.param(OktaGroupId.ADMIN.id_list,
                     status.HTTP_200_OK, id="success"),
        pytest.param(OktaGroupId.SUPERVISOR.id_list,
                     status.HTTP_403_FORBIDDEN, id="success"),
        pytest.param(OktaGroupId.MANAGER.id_list,
                     status.HTTP_403_FORBIDDEN, id="success"),
        pytest.param(OktaGroupId.ASSISTANT.id_list,
                     status.HTTP_403_FORBIDDEN, id="success"),
        pytest.param([], status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_delete_user_by_role_id(
    client: TestClient,
    teardown_before_test,
    db: Session,
    create_company,
    create_departments,
    create_user,
    teardown,
    okta_group_id,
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
    user_in = schemas.AdminUserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password="11aaAA!!",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.USER_ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.admin_user.create(db, obj_in=user_in)  # noqa: F841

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
            [*[SimpleNamespace(**dict(id=id)) for id in okta_group_id],],
            None,
            None,
        ),
    )
    mocker.patch('app.core.auth.delete_clerk_user',
                 return_value={'object': 'user', 'id': create_user.uuid, 'deleted': True})

    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/users/{create_user.uuid}",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status
    if r.status_code == status.HTTP_200_OK:
        user = crud.user.get_by_uuid(db, uuid=create_user.uuid)
        assert user is None
