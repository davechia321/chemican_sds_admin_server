from datetime import datetime, timezone, timedelta
from types import SimpleNamespace
import base64
import uuid

from app import crud, schemas
from app.constant.enum import CompanyFeatureId, PlanId, RoleId, OktaGroupId, AttachmentLimitId
from app.core.config import settings
from app.models.sds import Sds
from app.models.user import User
from app.tests.constant.seed import (customer_company_other_user_phone,
                                     customer_company_other_user_position)
from app.tests.utils.utils import random_email
from app.tests.utils.creator import create_company_feature_switch_schedule, create_company_v2, configure_enforce_2fa

import pytest
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


@pytest.mark.parametrize(
    ["password", "expected_status"],
    [
      pytest.param("11aaAA!!", status.HTTP_200_OK, id="success"),
      pytest.param("11AAAA!!", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),  # noqa
      pytest.param("11aaaa!!", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),  # noqa
      pytest.param("aaaaAA!!", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),  # noqa
      pytest.param("11aaAAAA", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),  # noqa
      pytest.param("11AAaa≦≦", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),  # noqa
      pytest.param("11AAaa!", status.HTTP_422_UNPROCESSABLE_ENTITY, id="fail"),
    ],
)
def test_create_company_with_user_success(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    mock_slack_notification,
    password,
    expected_status,
    teardown,
    mocker,
):
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id))
               for id in settings.OKTA_GROUP_ID_ADMIN],],
            None,
            None,
        ),
    )
    mocker.patch('app.core.auth.create_clerk_user',
                 return_value={'status': 'success'})
    email = random_email()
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
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),  # noqa
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),  # noqa
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert r.status_code == expected_status


@pytest.mark.parametrize(
    ["okta_group_id", "expected_status"],
    [
        pytest.param(OktaGroupId.ADMIN.id_list,
                     status.HTTP_200_OK, id="success"),
        pytest.param(OktaGroupId.SUPERVISOR.id_list,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(OktaGroupId.MANAGER.id_list,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(OktaGroupId.ASSISTANT.id_list,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param([], status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_create_company_with_user_fail_with_manager(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    db: Session,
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
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.USER_ADMIN,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.admin_user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()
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
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),  # noqa
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),  # noqa
    }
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
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    assert r.status_code == expected_status


@pytest.mark.parametrize(
    ["okta_group_id", "expected_status", "expected_company_length"],
    [
        pytest.param(OktaGroupId.ADMIN.id_list,
                     status.HTTP_200_OK, 1, id="success"),
        pytest.param(OktaGroupId.SUPERVISOR.id_list,
                     status.HTTP_200_OK, 1, id="success"),
        pytest.param(OktaGroupId.MANAGER.id_list,
                     status.HTTP_200_OK, 1, id="success"),
        pytest.param(OktaGroupId.ASSISTANT.id_list,
                     status.HTTP_200_OK, 1, id="success"),
        pytest.param([], status.HTTP_403_FORBIDDEN, 0, id="fail"),
    ],
)
def test_get_companies(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    okta_group_id,
    expected_status,
    expected_company_length,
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
        password=settings.FIRST_SUPERUSER_PASSWORD,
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

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies",
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        response = r.json()
        assert len(response) == 1


@pytest.mark.parametrize(
    ["okta_group_id", "expected_status", "expected_company_length"],
    [
        pytest.param(OktaGroupId.ADMIN.id_list,
                     status.HTTP_200_OK, 1, id="success"),
        pytest.param(OktaGroupId.SUPERVISOR.id_list,
                     status.HTTP_200_OK, 1, id="success"),
        pytest.param(OktaGroupId.MANAGER.id_list,
                     status.HTTP_200_OK, 1, id="success"),
        pytest.param(OktaGroupId.ASSISTANT.id_list,
                     status.HTTP_200_OK, 1, id="success"),
        pytest.param([], status.HTTP_403_FORBIDDEN, 0, id="fail"),
    ],
)
def test_get_company_sds(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    mock_get_signed_url_success,
    mock_get_file_success,
    db: Session,
    teardown,
    okta_group_id,
    expected_status,
    expected_company_length,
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
        password=settings.FIRST_SUPERUSER_PASSWORD,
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

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}/sdses/{create_sds_assort.uuid}/pdf",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status
    if expected_status == status.HTTP_200_OK:
        response = r.json()
        assert f"b'{response['data']}'" == f"{base64.b64encode(b'success')}"


@pytest.mark.parametrize(
    ["okta_group_id", "expected_status", "expected_company_length"],
    [
        pytest.param(OktaGroupId.ADMIN.id_list,
                     status.HTTP_200_OK, 2, id="success"),
        pytest.param(OktaGroupId.SUPERVISOR.id_list,
                     status.HTTP_403_FORBIDDEN, 1, id="fail"),
        pytest.param(OktaGroupId.MANAGER.id_list,
                     status.HTTP_403_FORBIDDEN, 1, id="fail"),
        pytest.param(OktaGroupId.ASSISTANT.id_list,
                     status.HTTP_403_FORBIDDEN, 1, id="fail"),
        pytest.param([], status.HTTP_403_FORBIDDEN, 1, id="fail"),
    ],
)
def test_create_company(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    okta_group_id,
    expected_status,
    expected_company_length,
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
        password=settings.FIRST_SUPERUSER_PASSWORD,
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

    data = {
        "name": "1",
        "plan_id": PlanId.FREE,
        "subscribed_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies",
        json=data,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )

    companies = crud.company.get_all(db, skip=0, limit=100)
    db.commit()

    assert r.status_code == expected_status
    assert len(companies) == expected_company_length


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["okta_group_id", "expected_status"],
    [
        pytest.param(OktaGroupId.ADMIN.id_list,
                     status.HTTP_200_OK, id="success"),
        pytest.param(OktaGroupId.SUPERVISOR.id_list,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(OktaGroupId.MANAGER.id_list,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param(OktaGroupId.ASSISTANT.id_list,
                     status.HTTP_403_FORBIDDEN, id="fail"),
        pytest.param([], status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_update_company(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    create_company,
    db: Session,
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
        password=settings.FIRST_SUPERUSER_PASSWORD,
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
    JST = timezone(timedelta(hours=+9), 'JST')
    data = {
        "name": "1",
        "plan_id": PlanId.PAID_UNLIMITED,
        "attachment_limit_id": AttachmentLimitId.LIMIT_1,
        "subscribed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
        "renewed_at": datetime.now(JST).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}",  # noqa
        json=data,
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status

    if expected_status == status.HTTP_200_OK:
        company = crud.company.get_by_uuid(db, uuid=create_company.uuid)
        if company is None:
            raise Exception("company not found")
        db.commit()
        assert company.name == "1"
        assert company.plan_id == PlanId.PAID_UNLIMITED
        assert company.subscribed_at.timestamp() == datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc).timestamp()  # noqa
        assert company.renewed_at.timestamp() == datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc).timestamp()  # noqa


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    [
        "okta_group_id",
        "expected_status",
        "expected_company_length",
        "expected_company_user_length",
        "expected_company_sds_length",
    ],
    [
      pytest.param(OktaGroupId.ADMIN.id_list,
                   status.HTTP_200_OK, 1, 0, 0, id="success"),
      pytest.param(OktaGroupId.SUPERVISOR.id_list, status.HTTP_403_FORBIDDEN, 2, 1, 1, id="fail"),  # noqa
      pytest.param(OktaGroupId.MANAGER.id_list, status.HTTP_403_FORBIDDEN, 2, 1, 1, id="fail"),  # noqa
      pytest.param(OktaGroupId.ASSISTANT.id_list, status.HTTP_403_FORBIDDEN, 2, 1, 1, id="fail"),  # noqa
      pytest.param([], status.HTTP_403_FORBIDDEN, 2, 1, 1, id="fail"),  # noqa
    ],
)
def test_delete_company(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    db: Session,
    teardown,
    okta_group_id,
    expected_status,
    expected_company_length,
    expected_company_user_length,
    expected_company_sds_length,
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
        role_id=RoleId.USER_ADMIN,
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
            [*[SimpleNamespace(**dict(id=id)) for id in okta_group_id],],
            None,
            None,
        ),
    )
    mocker.patch('app.core.auth.delete_clerk_user',
                 return_value={'object': 'user', 'id': 'test', 'deleted': True})
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{create_company.uuid}",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == expected_status

    company_list = crud.company.get_all(db)
    assert len(company_list) == expected_company_length
    db.commit()

    company_user_list = (
        db.query(User)
        .filter(User.company_id == create_company.uuid)
        .filter(User.deleted_at.is_(None))
        .all()
    )
    assert len(company_user_list) == expected_company_user_length

    sdses = (
        db.query(Sds)
        .filter(Sds.company_id == create_company.uuid)
        .filter(Sds.deleted_at.is_(None))
        .all()
    )
    assert len(sdses) == expected_company_sds_length
    db.commit()


def test_create_company_with_user_success_without_renewed_at(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    mock_slack_notification,
    db: Session,
    teardown,
    request_as_admin,
    mocker,
) -> None:
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id))
               for id in OktaGroupId.ADMIN.id_list],],
            None,
            None,
        ),
    )
    mocker.patch('app.core.auth.create_clerk_user',
                 return_value={'status': 'success'})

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
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),  # noqa
        "renewed_at": None,
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=dict(Authorization="Bearer thisismocktoken"),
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
    assert user.role_id == RoleId.USER_ADMIN
    assert user.position == customer_company_other_user_position
    assert user.phone == customer_company_other_user_phone
    assert user.is_active is True


def test_create_company_with_user_success_without_subscribed_at(
    client: TestClient,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    mock_slack_notification,
    db: Session,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id))
               for id in OktaGroupId.ADMIN.value],],
            None,
            None,
        ),
    )
    mocker.patch('app.core.auth.create_clerk_user',
                 return_value={'status': 'success'})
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
        "position": customer_company_other_user_position,
        "phone": customer_company_other_user_phone,
        "subscribed_at": None,
        "renewed_at": datetime.now(timezone(timedelta(hours=+9), 'JST')).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),  # noqa
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/users",
        json=data,
        headers=dict(Authorization="Bearer thisismocktoken"),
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
    assert user.role_id == RoleId.USER_ADMIN
    assert user.position == customer_company_other_user_position
    assert user.phone == customer_company_other_user_phone
    assert user.is_active is True


def test_count_companies(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_companies,
    create_superuser,
    request_as_admin,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id))
               for id in OktaGroupId.ASSISTANT.id_list],],
            None,
            None,
        ),
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/count",
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == status.HTTP_200_OK
    response = r.json()
    assert response["total"] == 12


def test_get_company_feature_switch_schedule(
    client: TestClient,
    db: Session,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    teardown,
    mocker
):
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id))
               for id in OktaGroupId.ADMIN.value], ],
            None,
            None,
        ),
    )

    company = create_company_v2(db=db)

    schedule = create_company_feature_switch_schedule(
        db=db,
        company_id=company.uuid,
        next_active_feature_ids=",".join(
            [CompanyFeatureId.CREATE_CHECKLIST.value,
                CompanyFeatureId.MANAGE_USER_PERMISSION.value]
        ),
        scheduled_at=datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc).strftime(
            "%Y-%m-%dT%H:%M:%S.%f%z"),
    )

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{company.uuid}/company_features/schedules",
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == status.HTTP_200_OK
    response = r.json()[0]
    assert response["company_id"] == schedule.company_id
    assert len(response["next_active_feature_ids"]) == 2
    assert response["scheduled_at"] == schedule.scheduled_at.strftime(
        "%Y-%m-%dT%H:%M:%S")
    assert response["completed_at"] is None
    assert response["deleted_at"] is None


def test_update_company_active_features(
    client: TestClient,
    db: Session,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    teardown,
    mocker
):
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id))
               for id in OktaGroupId.ADMIN.value], ],
            None,
            None,
        ),
    )
    mocker.patch('app.core.auth.logout_clerk_users',
                 return_value=True)
    company = create_company_v2(db=db, active_features=[CompanyFeatureId.ENFORCE_2FA.value])
    configure_enforce_2fa(db=db, company=company)
    
    data = {
        "company_features": [CompanyFeatureId.CREATE_CHECKLIST.value],
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{company.uuid}/active_features",
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == status.HTTP_200_OK
    updated_company = crud.company.get_company_detail(db=db, uuid=company.uuid)
    assert len(updated_company.company_active_features) == 1


def test_create_company_feature_switch_schedule(
    client: TestClient,
    db: Session,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    teardown,
    mocker
):
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id))
               for id in OktaGroupId.ADMIN.value], ],
            None,
            None,
        ),
    )

    company = create_company_v2(db=db)
    data = {
        "company_features": [
            CompanyFeatureId.CREATE_CHECKLIST.value,
        ],
        "scheduled_at": datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f%z"),
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{company.uuid}/active_features",
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == status.HTTP_200_OK


def test_delete_company_feature_switch_schedule(
    client: TestClient,
    db: Session,
    teardown_before_test,
    create_admin_company,
    create_admin_user,
    request_as_admin,
    teardown,
    mocker
):
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id))
               for id in OktaGroupId.ADMIN.value], ],
            None,
            None,
        ),
    )

    company = create_company_v2(db=db)
    schedule = create_company_feature_switch_schedule(
        db=db,
        company_id=company.uuid,
    )
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/companies/{company.uuid}/company_features/schedules/{schedule.id}",
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assert r.status_code == status.HTTP_200_OK

    # mock_slack_notification,
