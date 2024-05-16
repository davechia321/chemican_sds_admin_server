from datetime import datetime, timezone, timedelta
import pytest
import uuid

from app import crud, schemas
from app.constant.enum import PlanId, RoleId
from app.constant.constant import ACCESS_TOKEN_EXPIRE_MINUTES
from app.core.config import settings
from app.core.security import generate_jwt_token
from app.tests.utils.utils import random_email

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from fastapi import status


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["email", "password", "expected_status"],
    [
      pytest.param("f-oda@good-mgr.com", "11aaAA!!", status.HTTP_200_OK, id="success"),
      pytest.param("wrong_user@google.com", "11aaAA!!", status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param("wrong_user@google.com", "99bbCC$$", status.HTTP_400_BAD_REQUEST, id="fail"),
    ],
)
def test_create_access_token(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    email,
    password,
    expected_status,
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
    admin_email = "f-oda@good-mgr.com"
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password="11aaAA!!",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.ADMIN,
        phone="03-1111-1111",
        position="-",
        department="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()
    login_data = {
        "username": email,
        "password": password,
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )
    assert r.status_code == expected_status
    tokens = r.json()
    if r.status_code == status.HTTP_200_OK:
        assert "access_token" in tokens
        assert tokens["access_token"]
    else:
        assert "access_token" not in tokens


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_create_access_token_by_role_id(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    role_id,
    expected_status,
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
        password="11aaAA!!",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        department="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()
    login_data = {
        "username": admin_email,
        "password": "11aaAA!!",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )
    assert r.status_code == expected_status
    tokens = r.json()
    if r.status_code == status.HTTP_200_OK:
        assert "access_token" in tokens
        assert tokens["access_token"]
    else:
        assert "access_token" not in tokens


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_400_BAD_REQUEST, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_400_BAD_REQUEST, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_400_BAD_REQUEST, id="success"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_400_BAD_REQUEST, id="success"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_400_BAD_REQUEST, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_400_BAD_REQUEST, id="fail"),
    ],
)
def test_create_access_fail_with_not_activate_token_by_role_id(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    role_id,
    expected_status,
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
        password="11aaAA!!",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        department="-",
        is_active=False,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()
    login_data = {
        "username": admin_email,
        "password": "11aaAA!!",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=login_data
    )

    assert r.status_code == expected_status


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_recover_password_by_role_id(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mock_send_email,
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
        password="11aaAA!!",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        department="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/password-recovery/{admin_email}"
    )
    assert r.status_code == expected_status


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_reset_password_by_role_id(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mock_send_email,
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
        password="11aaAA!!",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        department="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    access_token = generate_jwt_token(
        uuid=admin_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    db.commit()
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/reset-password/",
        json=dict(
            token=access_token,
            password="99bbCC$$",
        ),
    )
    assert r.status_code == expected_status
