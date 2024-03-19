from typing import Dict

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud
from app.constant.enum import RoleId
from app.core.config import settings
from app.models.user import User
from app.schemas.company import CompanyCreate
from app.schemas.user import UserCreate, UserUpdatePassword
from app.tests.constant.seed import (
    customer_company_user_department,
    customer_company_user_phone,
    customer_company_user_position,
    customer_company_user_uuid,
)
from app.tests.utils.utils import random_email, random_lower_string


def user_authentication_headers(
    *, client: TestClient, email: str, password: str
) -> Dict[str, str]:
    data = {"username": email, "password": password}

    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/login/access-token", data=data)
    response = r.json()
    auth_token = response["access_token"]
    headers = {"Authorization": f"Bearer {auth_token}"}
    return headers


def create_random_user(db: Session) -> User:
    email = random_email()
    password = random_lower_string()
    user_in = UserCreate(
        uuid="",
        first_name=email,
        last_name=email,
        middle_name=email,
        email=email,
        password=password,
        role_id=RoleId.USER_VIEWER,
        company_id="",
        is_active=True,
        phone="",
        position="",
        department="",
    )
    user = crud.user.create(db=db, obj_in=user_in)
    db.commit()
    return user


def authentication_token_from_email(
    *, client: TestClient, email: str, db: Session
) -> Dict[str, str]:
    """
    Return a valid token for the user with given email.

    If the user doesn't exist it is created first.
    """
    password = random_lower_string()
    user = crud.user.get_by_email(db, email=email)
    if not user:
        company_id: str = "00cfcae9-8b3c-03ef-05b9-2786d46eac04"
        company_in_create = CompanyCreate(
            uuid=company_id,
            name="TEST株式会社",
            customer_id="cus_xxxxxxxxx",
            next_paid_at=None,
            subscription_id="",
            subscribed_at=None,
            renewed_at=None,
        )

        crud.company.create(db, obj_in=company_in_create)
        user_in_create = UserCreate(
            uuid=customer_company_user_uuid,
            first_name="緑谷出久",
            last_name="緑谷出久",
            middle_name="緑谷出久",
            company_id=company_id,
            email=email,
            password=password,
            role_id=RoleId.USER_VIEWER,
            is_active=True,
            phone=customer_company_user_phone,
            position=customer_company_user_position,
            department=customer_company_user_department,
        )
        user = crud.user.create(db, obj_in=user_in_create)
        db.commit()
    else:
        user_in_update = UserUpdatePassword(
            password=password,
        )
        user = crud.user.update_password(
            db, db_obj=user, obj_in=user_in_update)
        db.commit()

    return user_authentication_headers(client=client, email=email, password=password,)
