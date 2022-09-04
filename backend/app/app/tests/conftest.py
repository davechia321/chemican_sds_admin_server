from typing import Dict, Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


from app import crud, schemas
from app.core.config import settings
from app.db.session import SessionLocal
from app.main import app
from app.models.user import User
from app.models.company import Company
from app.tests.utils.user import authentication_token_from_email
from app.tests.utils.utils import get_superuser_token_headers
from app.enum.enum import PlanId


@pytest.fixture(scope="function")
def db() -> Generator:
    yield SessionLocal()


@pytest.fixture(scope="function")
def client() -> Generator:
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="function")
def superuser_token_headers(client: TestClient) -> Dict[str, str]:
    return get_superuser_token_headers(client)


@pytest.fixture(scope="function")
def normal_user_token_headers(client: TestClient, db: Session) -> Dict[str, str]:
    return authentication_token_from_email(
        client=client, email=settings.EMAIL_TEST_USER, db=db
    )


@pytest.fixture(scope="function")
def create_superuser():
    session = SessionLocal()
    company_in = schemas.CompanyCreate(
        name="株式会社GoodMoneyger",
        customer_id="",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841

    user_in = schemas.UserCreate(
        name="",
        email=settings.FIRST_SUPERUSER,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        is_superuser=True,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    return {
        "user": user,
        "company": company,
    }

@pytest.fixture(scope="function")
def create_company():
    session = SessionLocal()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        customer_id="cus_companybeforetest",
        uuid="0226ac9f-f2e7-791c-24ec-879737f336cf",
        next_paid_at=None
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841

    return company

@pytest.fixture(scope="function")
def create_user():
    session = SessionLocal()
    user_in = schemas.UserCreate(
        name="緑谷出久",
        password="password",
        email="f-oda+beforecompany@good-mgr.com",
        company_id="0226ac9f-f2e7-791c-24ec-879737f336cf",
        is_active=True,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841

    return user


@pytest.fixture(scope="function")
def teardown():
    yield
    session = SessionLocal()

    session.query(User).delete()
    session.commit()
    session = SessionLocal()
    session.query(Company).delete()

    session.commit()

