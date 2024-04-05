import copy
import datetime
import os
from typing import Dict, Generator, List

import boto3
import pytest
import requests
from app import crud, schemas
from app.constant.constant import LIMITED_LOGIN_WEEKS
from app.constant.enum import (LanguageId, PlanId, RoleId,
                               Section2GHSCategoryId, Section2GHSItemId,
                               StatusId)
from app.core.config import settings
from app.core.security import generate_jwt_token
from app.main import app
from app.models.assistant_log import AssistantLog
from app.models.assistant_log_assort import AssistantLogAssort
from app.models.assistant_log_cannot_analysis import AssistantLogCannotAnalysis
from app.models.assistant_log_cross_check import AssistantLogCrossCheck
from app.models.assistant_log_cross_check_comment import \
    AssistantLogCrossCheckComment
from app.models.company import Company
from app.models.department import Department
from app.models.department_user import DepartmentUser
from app.models.dynamic_list import DynamicList
from app.models.dynamic_list_result import DynamicListResult
from app.models.sds import Sds
from app.models.sds_department import SdsDepartment
from app.models.sds_product import SdsProduct
from app.models.sds_section1 import (SdsSection1Importer,
                                     SdsSection1Manufacturer)
from app.models.sds_section2 import SdsSection2, SdsSection2Hazard
from app.models.sds_section2_label import SdsSection2Label
from app.models.sds_section3 import (SdsSection3, SdsSection3Cas,
                                     SdsSection3Material)
from app.models.sds_section8 import (SdsSection8, SdsSection8ACGIH,
                                     SdsSection8ACGIHCas,
                                     SdsSection8ACGIHMaterial,
                                     SdsSection8DNELDMEL,
                                     SdsSection8DNELDMELCas,
                                     SdsSection8DNELDMELMaterial,
                                     SdsSection8JSOH, SdsSection8JSOHCas,
                                     SdsSection8JSOHMaterial)
from app.models.sds_section9 import (SdsSection9, SdsSection9BoilingPoint,
                                     SdsSection9FlashPoint)
from app.models.sds_section14 import SdsSection14
from app.models.sds_section15 import (SdsSection15, SdsSection15Cas,
                                      SdsSection15Material)
from app.models.sds_type import SdsType
from app.models.sds_section_updated_by_ai import SdsSectionUpdatedByAi
from app.models.sds_tag import SdsTag
from app.models.tag import Tag
from app.models.user import User
from app.models.user_reanalysis_comment import UserReanalysisComment
from app.models.whitelist_ip import WhitelistIp
from app.tests.constant.seed import (assistant_user2_department,
                                     assistant_user2_email,
                                     assistant_user2_name,
                                     assistant_user2_phone,
                                     assistant_user2_position,
                                     assistant_user2_uuid,
                                     assistant_user_department,
                                     assistant_user_email, assistant_user_name,
                                     assistant_user_phone,
                                     assistant_user_position,
                                     assistant_user_uuid,
                                     bot_user_uuid,
                                     customer_company_customer_id,
                                     customer_company_other_user_department,
                                     customer_company_other_user_email,
                                     customer_company_other_user_name,
                                     customer_company_other_user_phone,
                                     customer_company_other_user_position,
                                     customer_company_other_user_uuid,
                                     customer_company_payment_method_id,
                                     customer_company_phone,
                                     customer_company_renewed_at,
                                     customer_company_sds_name,
                                     customer_company_sds_note,
                                     customer_company_sds_timestamp,
                                     customer_company_sds_url,
                                     customer_company_sds_uuid,
                                     customer_company_subscribed_at,
                                     customer_company_subscription_id,
                                     customer_company_subscription_schedule_id,
                                     customer_company_user_department,
                                     customer_company_user_email,
                                     customer_company_user_phone,
                                     customer_company_user_position,
                                     customer_company_user_uuid,
                                     customer_company_uuid,
                                     manager_user_department,
                                     manager_user_email, manager_user_name,
                                     manager_user_phone, manager_user_position,
                                     manager_user_uuid,
                                     other_customer_company_customer_id,
                                     other_customer_company_phone,
                                     other_customer_company_sds_name,
                                     other_customer_company_sds_note,
                                     other_customer_company_sds_timestamp,
                                     other_customer_company_sds_uuid,
                                     other_customer_company_subscription_id,
                                     other_customer_company_user_department,
                                     other_customer_company_user_email,
                                     other_customer_company_user_phone,
                                     other_customer_company_user_position,
                                     other_customer_company_user_uuid,
                                     other_customer_company_uuid,
                                     super_company_name, super_company_phone,
                                     super_user_department, super_user_phone,
                                     super_user_position, super_user_uuid,
                                     supervisor_user2_department,
                                     supervisor_user2_email,
                                     supervisor_user2_name,
                                     supervisor_user2_phone,
                                     supervisor_user2_position,
                                     supervisor_user2_uuid,
                                     supervisor_user_department,
                                     supervisor_user_email,
                                     supervisor_user_name,
                                     supervisor_user_phone,
                                     supervisor_user_position,
                                     supervisor_user_uuid)
from app.tests.utils.user import authentication_token_from_email
from app.tests.utils.utils import get_superuser_token_headers
from botocore import stub
from fastapi.testclient import TestClient
from jose import jwt
from pydantic import PostgresDsn
from sqlalchemy import update
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


@pytest.fixture(scope="function")
def db(mocker, worker_id) -> Generator:
    # デバッグの際はecho=TrueにするとSQLがLog出力される
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = SessionLocal()

    mocker.patch(
        "app.api.deps.SessionLocal",
        return_value=session,
    )

    yield session

    session.close()

@pytest.fixture(scope="function")
def client(worker_id) -> Generator:
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="function")
def superuser_token_headers(client: TestClient, worker_id, mocker) -> Dict[str, str]:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    mocker.patch(
        "app.api.deps.SessionLocal",
        return_value=session,
    )
    return get_superuser_token_headers(client)


@pytest.fixture(scope="function")
def botuser_token_headers(client: TestClient, worker_id, mocker) -> Dict[str, str]:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()

    mocker.patch(
        "app.api.deps.SessionLocal",
        return_value=session,
    )
    return authentication_token_from_email(
        client=client, email="f-oda+bot@good-mgr.com", db=session
    )


@pytest.fixture(scope="function")
def normal_user_token_headers(client: TestClient, worker_id, mocker) -> Dict[str, str]:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()

    mocker.patch(
        "app.api.deps.SessionLocal",
        return_value=session,
    )
    user = crud.user.get_by_email(session, email=customer_company_user_email)

    access_token = generate_jwt_token(
        uuid=user.uuid,
        delta=datetime.timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
    )

    return {
        "Authorization": f"Bearer {access_token}",
        "token_type": "bearer",
    }


@pytest.fixture(scope="function")
def assistant_user_token_headers(client: TestClient, worker_id, mocker) -> Dict[str, str]:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()

    mocker.patch(
        "app.api.deps.SessionLocal",
        return_value=session,
    )

    return authentication_token_from_email(
        client=client, email=assistant_user_email, db=session
    )


@pytest.fixture(scope="function")
def manager_user_token_headers(client: TestClient, worker_id, mocker) -> Dict[str, str]:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()

    mocker.patch(
        "app.api.deps.SessionLocal",
        return_value=session,
    )

    return authentication_token_from_email(
        client=client, email=manager_user_email, db=session
    )


@pytest.fixture(scope="function")
def supervisor_user_token_headers(client: TestClient, worker_id, mocker) -> Dict[str, str]:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()

    mocker.patch(
        "app.api.deps.SessionLocal",
        return_value=session,
    )

    return authentication_token_from_email(
        client=client, email=supervisor_user_email, db=session
    )


@pytest.fixture(scope="function")
def supervisor_user2_token_headers(client: TestClient, worker_id, mocker) -> Dict[str, str]:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()

    mocker.patch(
        "app.api.deps.SessionLocal",
        return_value=session,
    )

    return authentication_token_from_email(
        client=client, email=supervisor_user2_email, db=session
    )


@pytest.fixture(scope="function")
def assistant_user2_token_headers(client: TestClient, worker_id, mocker) -> Dict[str, str]:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()

    mocker.patch(
        "app.api.deps.SessionLocal",
        return_value=session,
    )

    return authentication_token_from_email(
        client=client, email=assistant_user2_email, db=session
    )


@pytest.fixture(scope="function")
def other_company_user_token_headers(
    client: TestClient, db: Session, mocker
) -> Dict[str, str]:
    user = crud.user.get_by_email(db, email=other_customer_company_user_email)

    access_token = generate_jwt_token(
        uuid=user.uuid,
        delta=datetime.timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
    )

    mocker.patch(
        "app.api.deps.SessionLocal",
        return_value=db,
    )

    return {
        "Authorization": f"Bearer {access_token}",
        "token_type": "bearer",
    }


@pytest.fixture(scope="function")
def language_detect_api_token_headers(
    client: TestClient, db: Session, mocker
) -> Dict[str, str]:
    
    mocker.patch(
        "app.api.deps.SessionLocal",
        return_value=db,
    )
    access_payload = {
        "token_type": "access_token",
        "project": os.environ["PROJECT_NAME"],
    }
    access_token = jwt.encode(
        access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
    )

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
    }
    return headers


@pytest.fixture(scope="function")
def create_superuser(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()

    company_in = schemas.CompanyCreate(
        name=super_company_name,
        customer_id="",
        phone=super_company_phone,
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841

    user_in = schemas.UserCreate(
        uuid=super_user_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=settings.FIRST_SUPERUSER,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.ADMIN,
        phone=super_user_phone,
        position=super_user_position,
        department=super_user_department,
        is_active=True,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841

    res = {
        "user": copy.deepcopy(user),
        "company": copy.deepcopy(user),
    }
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_expired_unactivated_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name=super_company_name,
        customer_id="",
        phone=super_company_phone,
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841

    user_in = schemas.UserCreate(
        uuid=super_user_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=settings.FIRST_SUPERUSER,
        password="password",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.ADMIN,
        phone=super_user_phone,
        position=super_user_position,
        department=super_user_department,
        is_active=False,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841

    two_weeks_ago = datetime.datetime.now(
    ) - datetime.timedelta(weeks=LIMITED_LOGIN_WEEKS)
    stmt = (
        update(User.__table__)
        .where(User.uuid == user.uuid)
        .values(created_at=two_weeks_ago)
    )
    session.execute(stmt)

    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_halfways_unactivated_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name=super_company_name,
        customer_id="",
        phone=super_company_phone,
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841

    user_in = schemas.UserCreate(
        uuid=super_user_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=settings.FIRST_SUPERUSER,
        password="password",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.ADMIN,
        phone=super_user_phone,
        position=super_user_position,
        department=super_user_department,
        is_active=False,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841

    half_weeks_ago = datetime.datetime.now(
    ) - datetime.timedelta(days=LIMITED_LOGIN_WEEKS*7/2 - 1)
    stmt = (
        update(User.__table__)
        .where(User.uuid == user.uuid)
        .values(created_at=half_weeks_ago)
    )
    session.execute(stmt)

    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_recent_unactivated_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name=super_company_name,
        customer_id="",
        phone=super_company_phone,
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841

    user_in = schemas.UserCreate(
        uuid=super_user_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=settings.FIRST_SUPERUSER,
        password="password",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.ADMIN,
        phone=super_user_phone,
        position=super_user_position,
        department=super_user_department,
        is_active=False,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841

    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_admin_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name=super_company_name,
        customer_id="",
        phone=super_company_phone,
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_admin_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=super_user_uuid,
        first_name="アドミン太郎",
        last_name="アドミン太郎",
        middle_name="アドミン太郎",
        email=settings.FIRST_SUPERUSER,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.ADMIN,
        phone=super_user_phone,
        position=super_user_position,
        department=super_user_department,
        is_active=True,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_bot_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=bot_user_uuid,
        first_name="ボット",
        last_name="ボット",
        middle_name="ボット",
        email="f-oda+bot@good-mgr.com",
        password="password",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.ADMIN,
        phone="",
        position="",
        department="",
        is_active=True,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_deactivated_manager_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=manager_user_uuid,
        first_name=manager_user_name,
        last_name=manager_user_name,
        middle_name=manager_user_name,
        email=manager_user_email,
        phone=manager_user_phone,
        position=manager_user_position,
        department=manager_user_department,
        password="password",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.MANAGER,
        is_active=False,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_manager_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=manager_user_uuid,
        first_name=manager_user_name,
        last_name=manager_user_name,
        middle_name=manager_user_name,
        email=manager_user_email,
        phone=manager_user_phone,
        position=manager_user_position,
        department=manager_user_department,
        password="password",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.MANAGER,
        is_active=True,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_deactivated_supervisor_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=supervisor_user_uuid,
        first_name=supervisor_user_name,
        last_name=supervisor_user_name,
        middle_name=supervisor_user_name,
        email=supervisor_user_email,
        phone=supervisor_user_phone,
        position=supervisor_user_position,
        department=supervisor_user_department,
        password="password",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.SUPERVISOR,
        is_active=False,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_supervisor_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=supervisor_user_uuid,
        first_name=supervisor_user_name,
        last_name=supervisor_user_name,
        middle_name=supervisor_user_name,
        email=supervisor_user_email,
        phone=supervisor_user_phone,
        position=supervisor_user_position,
        department=supervisor_user_department,
        password="password",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.SUPERVISOR,
        is_active=True,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_supervisor_user2(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=supervisor_user2_uuid,
        first_name=supervisor_user2_name,
        last_name=supervisor_user2_name,
        middle_name=supervisor_user2_name,
        email=supervisor_user2_email,
        phone=supervisor_user2_phone,
        position=supervisor_user2_position,
        department=supervisor_user2_department,
        password="password",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.SUPERVISOR,
        is_active=True,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_deactivated_assistant_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=assistant_user_uuid,
        first_name=assistant_user_name,
        last_name=assistant_user_name,
        middle_name=assistant_user_name,
        email=assistant_user_email,
        phone=assistant_user_phone,
        position=assistant_user_position,
        department=assistant_user_department,
        password="password",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.ASSISTANT,
        is_active=False,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_assistant_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=assistant_user_uuid,
        first_name=assistant_user_name,
        last_name=assistant_user_name,
        middle_name=assistant_user_name,
        email=assistant_user_email,
        phone=assistant_user_phone,
        position=assistant_user_position,
        department=assistant_user_department,
        password="password",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.ASSISTANT,
        is_active=True,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_assistant_user2(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=assistant_user2_uuid,
        first_name=assistant_user2_name,
        last_name=assistant_user2_name,
        middle_name=assistant_user2_name,
        email=assistant_user2_email,
        phone=assistant_user2_phone,
        position=assistant_user2_position,
        department=assistant_user2_department,
        password="password",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=RoleId.ASSISTANT,
        is_active=True,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.FREE,
        next_paid_at=None,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_companies(worker_id) -> List[Company]:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    res = []
    for i in range(10):
        company_in = schemas.CompanyCreate(
            name=f"{i}",
            phone=f"{i}",
            customer_id=f"{i}",
            uuid=f"{i}",
            plan_id=PlanId.FREE,
            next_paid_at=None,
            subscription_id=f"{i}",
            renewed_at=None,
            subscribed_at=None,
        )
        company = crud.company.create(session, obj_in=company_in)  # noqa: F841
        res.append(copy.deepcopy(company))
        session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_free_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.FREE,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=None,
        renewed_at=None,
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_trial_100_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.TRIAL_100,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(
            customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(
            customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_trial_300_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.TRIAL_300,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(
            customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(
            customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_trial_500_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.TRIAL_500,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(
            customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(
            customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_starter_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.STARTER,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(
            customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(
            customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_starter_2500_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.STARTER_2500,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(
            customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(
            customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_growth_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.GROWTH,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(
            customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(
            customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_growth_5000_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.GROWTH_5000,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(
            customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(
            customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_growth_7500_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.GROWTH_7500,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(
            customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(
            customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_business_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.BUSINESS,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(
            customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(
            customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_enterprise_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.ENTERPRISE,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(
            customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(
            customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_deleted_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.FREE,
        next_paid_at=None,
        subscription_id="",
        renewed_at=None,
        deleted_at=datetime.datetime.fromtimestamp(0),
        subscribed_at=None,
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_free_other_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    company_in = schemas.CompanyCreate(
        name="株式会社別の企業です",
        phone=other_customer_company_phone,
        customer_id=other_customer_company_customer_id,
        uuid=other_customer_company_uuid,
        plan_id=PlanId.FREE,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=other_customer_company_subscription_id,
        subscribed_at=None,
        renewed_at=None,
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_deactivate_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=customer_company_user_uuid,
        first_name="緑谷出久",
        last_name="緑谷出久",
        middle_name="緑谷出久",
        password="password",
        email=customer_company_user_email,
        company_id=customer_company_uuid,
        role_id=RoleId.USER_VIEWER,
        phone=customer_company_user_phone,
        position=customer_company_user_position,
        department=customer_company_user_department,
        is_active=False,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=customer_company_user_uuid,
        first_name="緑谷出久",
        last_name="緑谷出久",
        middle_name="緑谷出久",
        password="password",
        email=customer_company_user_email,
        company_id=customer_company_uuid,
        role_id=RoleId.USER_VIEWER,
        phone=customer_company_user_phone,
        position=customer_company_user_position,
        is_active=True,
    )
    user = crud.user.create(session, obj_in=user_in)
    department = crud.department.create(session, obj_in=schemas.DepartmentCreate(
        name=customer_company_user_department,
        company_id=customer_company_uuid,
    ))
    crud.department_user.create(session, obj_in=schemas.DepartmentUserCreate(
        department_id=department.uuid,
        user_id=user.uuid
    ))
    session.commit()
    res = crud.user.get(session, customer_company_user_uuid)

    return res


@pytest.fixture(scope="function")
def create_company_other_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=customer_company_other_user_uuid,
        first_name=customer_company_other_user_name,
        last_name=customer_company_other_user_name,
        middle_name=customer_company_other_user_name,
        password="password",
        email=customer_company_other_user_email,
        company_id=customer_company_uuid,
        is_active=True,
        role_id=RoleId.USER_VIEWER,
        phone=customer_company_other_user_phone,
        position=customer_company_other_user_position,
        department=customer_company_other_user_department,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_other_company_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=other_customer_company_user_uuid,
        first_name="緑谷出久",
        last_name="緑谷出久",
        middle_name="緑谷出久",
        password="password",
        email=other_customer_company_user_email,
        company_id=other_customer_company_uuid,
        is_active=True,
        role_id=RoleId.USER_VIEWER,
        phone=other_customer_company_user_phone,
        position=other_customer_company_user_position,
        department=other_customer_company_user_department,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_deleted_user(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    user_in = schemas.UserCreate(
        uuid=customer_company_user_uuid,
        first_name="緑谷出久",
        last_name="緑谷出久",
        middle_name="緑谷出久",
        password="password",
        email=customer_company_user_email,
        company_id=customer_company_uuid,
        is_active=True,
        deleted_at=datetime.datetime.fromtimestamp(0),
        role_id=RoleId.USER_VIEWER,
        phone=customer_company_user_phone,
        position=customer_company_user_position,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_whitelist_ip(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    whitelist_ip_in = schemas.WhitelistIpCreate(
        company_id=customer_company_uuid,
        ip_address="127.0.0.1",
        name="株式会社Before Test:IPアドレス",
    )
    whitelist_ip = crud.whitelist_ip.create(
        session, obj_in=whitelist_ip_in
    )  # noqa: F841
    res = copy.deepcopy(whitelist_ip)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_sds_completed(worker_id) -> Sds:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.COMPLETED,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="手のひら用消毒液",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="",
                ),
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=0,
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=i,
                        category_id=Section2GHSCategoryId(1000000 + i),
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=0,
                                sds_id=customer_company_sds_uuid,
                                sds_section2_id=0,
                                hazard_id=2000000 + i + j,
                            ) for j in range(5) if i in [
                                Section2GHSItemId.REPRODUCTIVE_TOXICITY,
                                Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE,
                                Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE
                            ]
                        ],
                    )
                    for i in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition_id=0,
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequality_sign=9,
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=customer_company_sds_uuid,
                                    cas_number="123-111-4444",
                                    deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="田中商事株式会社",
                        address="東京都中央区築地1-2-3",
                        phone="012-333-333",
                        email="example@example.com",
                    ),
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="富士陶業株式会社",
                        address="静岡県大和1-3-3",
                        phone="084-587-8201",
                        email="example@example.com",
                    ),
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=customer_company_sds_uuid,
                        category_concentration_id=200,
                        category_dust_id=200,
                        category_dust_respirable_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=customer_company_sds_uuid,
                        category_user_id=200,
                        category_term_id=200,
                        category_dust_route_id=200,
                        category_measurement_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=customer_company_sds_uuid,
                        category_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    )
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        flash_point=f"{k}",
                        unit_id=100,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        boiling_point=f"{k}",
                        unit_id=100,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],

            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=customer_company_sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    res = copy.deepcopy(sds)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_sds_processed(worker_id) -> Sds:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.PROCESSED,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="手のひら用消毒液",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="",
                ),
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=0,
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=i,
                        category_id=1000000 + i,
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=0,
                                sds_id=customer_company_sds_uuid,
                                sds_section2_id=0,
                                hazard_id=2000000 + i + j,
                            ) for j in range(5) if i in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    )
                    for i in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition_id=0,
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequality_sign=9,
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=customer_company_sds_uuid,
                                    cas_number="123-111-4444",
                                    deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="田中商事株式会社",
                        address="東京都中央区築地1-2-3",
                        phone="012-333-333",
                        email="example@example.com",
                    ),
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="富士陶業株式会社",
                        address="静岡県大和1-3-3",
                        phone="084-587-8201",
                        email="example@example.com",
                    ),
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=customer_company_sds_uuid,
                        category_concentration_id=200,
                        category_dust_id=200,
                        category_dust_respirable_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=customer_company_sds_uuid,
                        category_user_id=200,
                        category_term_id=200,
                        category_dust_route_id=200,
                        category_measurement_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=customer_company_sds_uuid,
                        category_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    )
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        flash_point=f"{k}",
                        unit_id=100,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        boiling_point=f"{k}",
                        unit_id=100,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],

            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=customer_company_sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    session.commit()
    sds = crud.sds.get_sds(
        session,
        uuid=customer_company_sds_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_second_check_processing(worker_id) -> Sds:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.SECOND_CHECK_PROCESSING,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="手のひら用消毒液",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="",
                ),
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=0,
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=i,
                        category_id=1000000 + i,
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=0,
                                sds_id=customer_company_sds_uuid,
                                sds_section2_id=0,
                                hazard_id=2000000 + i + j,
                            ) for j in range(5) if i in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    )
                    for i in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition_id=0,
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequality_sign=9,
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=customer_company_sds_uuid,
                                    cas_number="123-111-4444",
                                    deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="田中商事株式会社",
                        address="東京都中央区築地1-2-3",
                        phone="012-333-333",
                        email="example@example.com",
                    ),
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="富士陶業株式会社",
                        address="静岡県大和1-3-3",
                        phone="084-587-8201",
                        email="example@example.com",
                    ),
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=customer_company_sds_uuid,
                        category_concentration_id=200,
                        category_dust_id=200,
                        category_dust_respirable_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=customer_company_sds_uuid,
                        category_user_id=200,
                        category_term_id=200,
                        category_dust_route_id=200,
                        category_measurement_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=customer_company_sds_uuid,
                        category_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    )
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        flash_point=f"{k}",
                        unit_id=100,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        boiling_point=f"{k}",
                        unit_id=100,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=customer_company_sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    res = copy.deepcopy(sds)
    session.commit()

    return res


@pytest.fixture(scope="function")
def create_sdses_assort_done(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()

    sds_in_list = [
        schemas.sds.SdsCreate(
            id=0,
            uuid=str(i),
            company_id=customer_company_uuid,
            deleted_at=None,
            name=customer_company_sds_name,
            replaced_name=customer_company_sds_name,
            timestamp=customer_company_sds_timestamp,
            created_by=customer_company_user_uuid,
            created_department=customer_company_user_department,
            updated_by=customer_company_user_uuid,
            published_at=datetime.date(2015, 4, 14),
            status_id=StatusId.ASSORT_DONE,
            note=customer_company_sds_note,
            admin_note="管理者用メモ",
            sds_products=[
                schemas.sds_product.SdsProductCreate(
                    name=f"product_{str(i)}",
                    sds_id=str(i),
                    deleted_at=None,
                    sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                        sds_id=str(i),
                        sds_product_id=0,
                        bomb=True,
                        fire=True,
                        fire_circle=True,
                        gas=True,
                        toxic=True,
                        corrosion=True,
                        exclamation=True,
                        health=True,
                        environment=True,
                        signal_words="",
                    ),
                    sds_section2_list=[
                        schemas.sds_section2.SdsSection2Create(
                            id=0,
                            sds_id=str(i),
                            sds_product_id=0,
                            deleted_at=None,
                            item_id=j,
                            category_id=1000000 + j,
                            sds_section2_hazard_list=[
                                schemas.sds_section2.SdsSection2HazardCreate(
                                    id=0,
                                    sds_id=str(i),
                                    sds_section2_id=0,
                                    hazard_id=2000000 + i + j,
                                ) for j in range(5) if i in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                            ],
                        )
                        for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                    ],
                    sds_section3=schemas.sds_section3.SdsSection3Create(
                        id=0,
                        sds_id=str(i),
                        sds_product_id=0,
                        composition_id=0,
                        material_list=[
                            schemas.sds_section3.SdsSection3MaterialCreate(
                                id=0,
                                sds_id=str(i),
                                sds_section3_id=0,
                                material_name="エタノール",
                                concentration="10% >",
                                encs_number="1234",
                                ishl_number="9876",
                                concentration_inequality_sign=9,
                                concentration_unit="%",
                                concentration_min=2.5,
                                concentration_max=90.5,
                                cas_list=[
                                    schemas.sds_section3.SdsSection3CasCreate(
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                        deleted_at=None,  # noqa E501
                                    ),
                                ],
                            )
                        ],
                    ),
                    sds_section1_importers=[
                        schemas.sds_section1.SdsSection1ImporterCreate(
                            sds_id=str(i),
                            sds_product_id=0,
                            name="田中商事株式会社",
                            address="東京都中央区築地1-2-3",
                            phone="012-333-333",
                            email="example@example.com",
                        ),
                    ],
                    sds_section1_manufacturers=[
                        schemas.sds_section1.SdsSection1ManufacturerCreate(
                            sds_id=str(i),
                            sds_product_id=0,
                            name="富士陶業株式会社",
                            address="静岡県大和1-3-3",
                            phone="084-587-8201",
                            email="example@example.com",
                        ),
                    ],
                    sds_section8_jsoh_list=[
                        schemas.sds_section8.SdsSection8JSOHCreate(
                            sds_id=customer_company_sds_uuid,
                            category_concentration_id=200,
                            category_dust_id=200,
                            category_dust_respirable_id=200,
                            concentration=200,
                            concentration_note="許容濃度の記載あり",
                            concentration_unit="ppm",
                            amount=20,
                            amount_note="許容濃度の記載あり",
                            amount_unit="mg/m3",
                            other="コメント",
                            material_list=[
                                schemas.sds_section8.SdsSection8JSOHMaterialCreate(  # noqa E501
                                    sds_id=customer_company_sds_uuid,
                                    material_name="エタノール",
                                    cas_list=[
                                        schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                            sds_id=customer_company_sds_uuid,
                                            cas_number="123-111-4444",
                                        )
                                    ],
                                ),
                            ],
                        )
                    ],
                    sds_section8_dnel_dmel_list=[
                        schemas.sds_section8.SdsSection8DNELDMELCreate(
                            sds_id=customer_company_sds_uuid,
                            category_user_id=200,
                            category_term_id=200,
                            category_dust_route_id=200,
                            category_measurement_id=200,
                            concentration=200,
                            concentration_note="許容濃度の記載あり",
                            concentration_unit="ppm",
                            amount=20,
                            amount_note="許容濃度の記載あり",
                            amount_unit="mg/m3",
                            other="その他",
                            material_list=[
                                schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                    sds_id=customer_company_sds_uuid,
                                    material_name="エタノール",
                                    cas_list=[
                                        schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                            sds_id=customer_company_sds_uuid,
                                            cas_number="123-111-4444",
                                        )
                                    ],
                                ),
                            ],
                        )
                    ],
                    sds_section8_acgih_list=[
                        schemas.sds_section8.SdsSection8ACGIHCreate(
                            sds_id=customer_company_sds_uuid,
                            category_id=200,
                            concentration=200,
                            concentration_note="許容濃度の記載あり",
                            concentration_unit="ppm",
                            amount=20,
                            amount_note="許容濃度の記載あり",
                            amount_unit="mg/m3",
                            other="コメント",
                            material_list=[
                                schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                    sds_id=customer_company_sds_uuid,
                                    material_name="エタノール",
                                    cas_list=[
                                        schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                            sds_id=customer_company_sds_uuid,
                                            cas_number="123-111-4444",
                                        )
                                    ],
                                ),
                            ],
                        )
                    ],
                    sds_section9_list=[
                        schemas.sds_section9.SdsSection9Create(
                            sds_id=customer_company_sds_uuid,
                            sds_product_id=0,
                            condition="気体",
                            flash_point="1200℃",
                            physical_condition="気体",
                            form="気体",
                            measurement_method="COC",
                        )
                    ],
                    sds_section9_flash_point_list=[
                        schemas.sds_section9.SdsSection9FlashPointCreate(
                            sds_id=customer_company_sds_uuid,
                            sds_product_id=0,
                            flash_point=f"{k}",
                            unit_id=100,
                            flash_point_min=k,
                            flash_point_max=k,
                            flash_point_inequality_sign=k,
                            measurement_method=f"{k}",
                        )
                        for k in range(3)
                    ],
                    sds_section9_boiling_point_list=[
                        schemas.sds_section9.SdsSection9BoilingPointCreate(
                            sds_id=customer_company_sds_uuid,
                            sds_product_id=0,
                            boiling_point=f"{k}",
                            unit_id=100,
                            boiling_point_min=k,
                            boiling_point_max=k,
                            boiling_point_inequality_sign=k,
                            measurement_method=f"{k}",
                        )
                        for k in range(3)
                    ],
                )
            ],
            sds_section8_list=[
                schemas.sds_section8.SdsSection8Create(
                    id=0,
                    sds_id=customer_company_sds_uuid, skin_protection="あり",
                )
            ],
            sds_section14=schemas.sds_section14.SdsSection14Create(
                sds_id=str(i), un_number="1294", deleted_at=None,
            ),
            sds_type=schemas.sds_type.SdsTypeCreate(
                sds_id=str(i),
                language_id=LanguageId.JA,
                fee=0,
                is_embedded=False,
                deleted_at=None,
            ),
        )
        for i in range(50)
    ]
    sdses = crud.sds.create_bulk(session, list_obj_in=sds_in_list)  # noqa E501
    session.commit()
    sdses = crud.sds.get_sdses(
        session,
        company_id=customer_company_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sdses)

    return res


@pytest.fixture(scope="function")
def create_sds_assort(worker_id) -> Sds:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.ASSORT,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="手のひら用消毒液",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    deleted_at=None,
                    signal_words="",
                ),
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition_id=0,
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequality_sign=9,
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=customer_company_sds_uuid,
                                    cas_number="123-111-4444",
                                    deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="田中商事株式会社",
                        address="東京都中央区築地1-2-3",
                        phone="012-333-333",
                        email="example@example.com",
                    ),
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="富士陶業株式会社",
                        address="静岡県大和1-3-3",
                        phone="084-587-8201",
                        email="example@example.com",
                    ),
                ],
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=0,
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=j,
                        category_id=1000000 + j,
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=0,
                                sds_id=customer_company_sds_uuid,
                                sds_section2_id=0,
                                hazard_id=2000000 + j + k,
                            ) for k in range(5) if j in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    )
                    for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_concentration_id=200,
                        category_dust_id=200,
                        category_dust_respirable_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_user_id=200,
                        category_term_id=200,
                        category_dust_route_id=200,
                        category_measurement_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section15_list=[
                    schemas.sds_section15.SdsSection15Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        law_id=100000000,
                        regulation1_id=200000000,
                        regulation2_id=200000000,
                        regulation3_id=200000000,
                        regulation4_id=200000000,
                        regulation5_id=200000000,
                        applicable=True,
                        text="AI入力",
                        material_list=[
                            schemas.sds_section15.SdsSection15MaterialCreate(
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section15.SdsSection15CasCreate(  # noqa E501
                                        id=0,
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    ),
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    ),
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        flash_point=f"{k}",
                        unit_id=100,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        boiling_point=f"{k}",
                        unit_id=100,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=customer_company_sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    session.commit()
    sds = crud.sds.get_sds(
        session,
        uuid=customer_company_sds_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )
    if sds is None:
        raise ValueError("sds is None")
    res = copy.deepcopy(sds)
    return res


@pytest.fixture(scope="function")
def create_sds_first_check_processing_nodata(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=None,
        revised_at=None,
        status_id=StatusId.FIRST_CHECK_PROCESSING,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[],
        sds_section8_list=[],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="", deleted_at=None,
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=customer_company_sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    session.commit()
    sds = crud.sds.get_sds(
        session,
        uuid=customer_company_sds_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_first_check_processing(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.FIRST_CHECK_PROCESSING,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="customer_company_sds_uuid",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="",
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="田中商事株式会社",
                        address="東京都中央区築地1-2-3",
                        phone="012-333-333",
                        email="example@example.com",
                    ),
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="富士陶業株式会社",
                        address="静岡県大和1-3-3",
                        phone="084-587-8201",
                        email="example@example.com",
                    ),
                ],
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=0,
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=j,
                        category_id=1000000 + j,
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=0,
                                sds_id=customer_company_sds_uuid,
                                sds_section2_id=0,
                                hazard_id=2000000 + j + k,
                            ) for k in range(5) if j in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    )
                    for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition_id=0,
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequality_sign=9,
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=customer_company_sds_uuid,
                                    cas_number="123-111-4444",
                                    deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_concentration_id=200,
                        category_dust_id=200,
                        category_dust_respirable_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_user_id=200,
                        category_term_id=200,
                        category_dust_route_id=200,
                        category_measurement_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    )
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        flash_point=f"{k}",
                        unit_id=100,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        boiling_point=f"{k}",
                        unit_id=100,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=customer_company_sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    session.commit()
    sds = crud.sds.get_sds(
        session,
        uuid=customer_company_sds_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_before_assort(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=None,
        revised_at=None,
        status_id=StatusId.UPLOADING,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="-",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="-", deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    session.commit()
    sds = crud.sds.get_sds(
        session,
        uuid=customer_company_sds_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_product_from_ai(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=None,
        revised_at=None,
        status_id=StatusId.FIRST_CHECK_PROCESSING,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name=str(i),
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    bomb=True,
                    fire=True,
                    fire_circle=True,
                    gas=True,
                    toxic=True,
                    corrosion=True,
                    exclamation=True,
                    health=True,
                    environment=True,
                    signal_words="",
                ),
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=0,
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=j,
                        category_id=Section2GHSCategoryId.DEFAULT,
                        sds_section2_hazard_list=[],
                    )
                    for j in Section2GHSItemId
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition_id=0,
                    material_list=[],
                ),
                sds_section1_importers=[],
                sds_section1_manufacturers=[],
                sds_section8_jsoh_list=[],
                sds_section8_dnel_dmel_list=[],
                sds_section8_acgih_list=[],
                sds_section9_list=[],
                sds_section9_flash_point_list=[],
                sds_section9_boiling_point_list=[],
            ) for i in range(3)
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="-",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="", deleted_at=None,
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=customer_company_sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    session.commit()
    sds = crud.sds.get_sds(
        session,
        uuid=customer_company_sds_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_before_assort_with_product(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=None,
        revised_at=None,
        status_id=StatusId.UPLOADING,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[schemas.sds_product.SdsProductCreate(
            name=f"{str(i)}",
            sds_id=customer_company_sds_uuid,
            deleted_at=None,
            sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                sds_id=customer_company_sds_uuid,
                sds_product_id=0,
                bomb=False,
                fire=False,
                fire_circle=False,
                gas=False,
                toxic=False,
                corrosion=False,
                exclamation=False,
                health=False,
                environment=False,
                signal_words="",
            ),
            sds_section1_importers=[],
            sds_section1_manufacturers=[],
            sds_section2_list=[
                schemas.sds_section2.SdsSection2Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    item_id=j,
                    category_id=Section2GHSCategoryId.DEFAULT,
                    sds_section2_hazard_list=[],
                )
                for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
            ],
            sds_section3=schemas.sds_section3.SdsSection3Create(
                id=0,
                sds_id=customer_company_sds_uuid,
                sds_product_id=0,
                composition_id=0,
                material_list=[],
            ),
            sds_section8_jsoh_list=[],
            sds_section8_dnel_dmel_list=[],
            sds_section8_acgih_list=[],
            sds_section9_list=[],
            sds_section9_flash_point_list=[],
            sds_section9_boiling_point_list=[],
            sds_section15_list=[],
        ) for i in range(3)],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="-",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="-", deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    session.commit()
    sds = crud.sds.get_sds(
        session,
        uuid=customer_company_sds_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_first_check_done(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.FIRST_CHECK_DONE,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="customer_company_sds_uuid",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="",
                ),
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=0,
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=j,
                        category_id=1000000 + j,
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=0,
                                sds_id=customer_company_sds_uuid,
                                sds_section2_id=0,
                                hazard_id=2000000 + j + k,
                            ) for k in range(5) if j in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    )
                    for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition_id=0,
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequality_sign=9,
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=customer_company_sds_uuid,
                                    cas_number="123-111-4444",
                                    deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="田中商事株式会社",
                        address="東京都中央区築地1-2-3",
                        phone="012-333-333",
                        email="example@example.com",
                    ),
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="富士陶業株式会社",
                        address="静岡県大和1-3-3",
                        phone="084-587-8201",
                        email="example@example.com",
                    ),
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_concentration_id=200,
                        category_dust_id=200,
                        category_dust_respirable_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_user_id=200,
                        category_term_id=200,
                        category_dust_route_id=200,
                        category_measurement_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    )
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        flash_point=f"{k}",
                        unit_id=100,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        boiling_point=f"{k}",
                        unit_id=100,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=customer_company_sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    session.commit()
    sds = crud.sds.get_sds(
        session,
        uuid=customer_company_sds_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_second_check_done(worker_id) -> Sds:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.SECOND_CHECK_DONE,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="customer_company_sds_uuid",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="",
                ),
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=0,
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=j,
                        category_id=1000000 + j,
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=0,
                                sds_id=customer_company_sds_uuid,
                                sds_section2_id=0,
                                hazard_id=2000000 + j + k,
                            ) for k in range(5) if j in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    )
                    for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    composition_id=0,
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequality_sign=9,
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=customer_company_sds_uuid,
                                    cas_number="123-111-4444",
                                    deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="田中商事株式会社",
                        address="東京都中央区築地1-2-3",
                        phone="012-333-333",
                        email="example@example.com",
                    ),
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="富士陶業株式会社",
                        address="静岡県大和1-3-3",
                        phone="084-587-8201",
                        email="example@example.com",
                    ),
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_concentration_id=200,
                        category_dust_id=200,
                        category_dust_respirable_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_user_id=200,
                        category_term_id=200,
                        category_dust_route_id=200,
                        category_measurement_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=customer_company_sds_uuid,
                        category_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    ),
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    ),
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        flash_point=f"{k}",
                        unit_id=100,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        boiling_point=f"{k}",
                        unit_id=100,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section15_list=[
                    schemas.sds_section15.SdsSection15Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        law_id=100000000,
                        regulation1_id=200000000,
                        regulation2_id=200000000,
                        regulation3_id=200000000,
                        regulation4_id=200000000,
                        regulation5_id=200000000,
                        applicable=True,
                        text="AI入力",
                        material_list=[
                            schemas.sds_section15.SdsSection15MaterialCreate(
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section15.SdsSection15CasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=customer_company_sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    session.commit()
    sds = crud.sds.get_sds(
        session,
        uuid=customer_company_sds_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_second_check_done2(worker_id) -> Sds:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        replaced_name=customer_company_sds_name,
        name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.SECOND_CHECK_DONE,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="customer_company_sds_uuid",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="",
                ),
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=0,
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=j,
                        category_id=1000000 + j,
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=0,
                                sds_id=customer_company_sds_uuid,
                                sds_section2_id=0,
                                hazard_id=2000000 + j + k,
                            ) for k in range(5) if j in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    )
                    for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    composition_id=0,
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequality_sign=9,
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=customer_company_sds_uuid,
                                    cas_number="50-00-0",
                                    deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="田中商事株式会社",
                        address="東京都中央区築地1-2-3",
                        phone="012-333-333",
                        email="example@example.com",
                    ),
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="富士陶業株式会社",
                        address="静岡県大和1-3-3",
                        phone="084-587-8201",
                        email="example@example.com",
                    ),
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=customer_company_sds_uuid,
                        category_dust_id=200,
                        category_concentration_id=200,
                        category_dust_respirable_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="50-00-0",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_user_id=200,
                        category_term_id=200,
                        category_dust_route_id=200,
                        category_measurement_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="50-00-0",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="50-00-0",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    ),
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    ),
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        flash_point=f"{k}",
                        unit_id=100,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        boiling_point=f"{k}",
                        unit_id=100,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section15_list=[
                    schemas.sds_section15.SdsSection15Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        law_id=100000000,
                        regulation1_id=200000000,
                        regulation2_id=200000000,
                        regulation3_id=200000000,
                        regulation4_id=200000000,
                        regulation5_id=200000000,
                        applicable=True,
                        text="AI入力",
                        material_list=[
                            schemas.sds_section15.SdsSection15MaterialCreate(
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section15.SdsSection15CasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="50-00-0",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=customer_company_sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    session.commit()
    sds = crud.sds.get_sds(
        session,
        uuid=customer_company_sds_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_analisys_processed(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.PROCESSED,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="customer_company_sds_uuid",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="",
                ),
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=0,
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=j,
                        category_id=1000000 + j,
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=0,
                                sds_id=customer_company_sds_uuid,
                                sds_section2_id=0,
                                hazard_id=2000000 + j + k,
                            ) for k in range(5) if j in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    )
                    for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition_id=0,
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequality_sign=9,
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=customer_company_sds_uuid,
                                    cas_number="123-111-4444",
                                    deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="田中商事株式会社",
                        address="東京都中央区築地1-2-3",
                        phone="012-333-333",
                        email="example@example.com",
                    ),
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        name="富士陶業株式会社",
                        address="静岡県大和1-3-3",
                        phone="084-587-8201",
                        email="example@example.com",
                    ),
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_concentration_id=200,
                        category_dust_id=200,
                        category_dust_respirable_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=customer_company_sds_uuid,
                        category_user_id=200,
                        category_term_id=200,
                        category_dust_route_id=200,
                        category_measurement_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=customer_company_sds_uuid,
                        category_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    )
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        flash_point=f"{k}",
                        unit_id=100,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        boiling_point=f"{k}",
                        unit_id=100,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=customer_company_sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    session.commit()
    sds = crud.sds.get_sds(
        session,
        uuid=customer_company_sds_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_uploading(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=customer_company_user_uuid,
        published_at=None,
        revised_at=None,
        status_id=StatusId.UPLOADING,
        note=customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=customer_company_sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    session.commit()
    sds = crud.sds.get_sds(
        session,
        uuid=customer_company_sds_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_other_company_sds_assort_done(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=other_customer_company_sds_uuid,
        company_id=other_customer_company_uuid,
        deleted_at=None,
        name=other_customer_company_sds_name,
        replaced_name=other_customer_company_sds_name,
        timestamp=other_customer_company_sds_timestamp,
        created_by=customer_company_user_uuid,
        created_department=customer_company_user_department,
        updated_by=other_customer_company_user_uuid,
        published_at=None,
        revised_at=None,
        status_id=StatusId.ASSORT_DONE,
        note=other_customer_company_sds_note,
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="product",
                sds_id=other_customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    bomb=True,
                    fire=True,
                    fire_circle=True,
                    gas=True,
                    toxic=True,
                    corrosion=True,
                    exclamation=True,
                    health=True,
                    environment=True,
                    signal_words="",
                ),
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=other_customer_company_sds_uuid,
                    sds_product_id=0,
                    composition_id=0,
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=other_customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequality_sign=9,
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=customer_company_sds_uuid,
                                    cas_number="123-111-4444",
                                    deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=other_customer_company_sds_uuid,
                        sds_product_id=0,
                        name="田中商事株式会社",
                        address="東京都中央区築地1-2-3",
                        phone="012-333-333",
                        email="example@example.com",
                    ),
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=other_customer_company_sds_uuid,
                        sds_product_id=0,
                        name="富士陶業株式会社",
                        address="静岡県大和1-3-3",
                        phone="084-587-8201",
                        email="example@example.com",
                    ),
                ],
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=0,
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=j,
                        category_id=1000000 + j,
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=0,
                                sds_id=customer_company_sds_uuid,
                                sds_section2_id=0,
                                hazard_id=2000000 + j + k,
                            ) for k in range(5) if j in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    )
                    for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=customer_company_sds_uuid,
                        category_concentration_id=200,
                        category_dust_id=200,
                        category_dust_respirable_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=customer_company_sds_uuid,
                        category_user_id=200,
                        category_term_id=200,
                        category_dust_route_id=200,
                        category_measurement_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=customer_company_sds_uuid,
                        category_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                sds_id=customer_company_sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                        sds_id=customer_company_sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    )
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        flash_point=f"{k}",
                        unit_id=100,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        boiling_point=f"{k}",
                        unit_id=100,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
            )
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=other_customer_company_sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=customer_company_sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    sds = crud.sds.create(session, obj_in=sds_in)  # noqa: F841
    session.commit()
    sds = crud.sds.get_sds(
        session,
        uuid=other_customer_company_sds_uuid,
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
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_assistant_log(worker_id) -> AssistantLog:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=assistant_user_uuid,
        sds_id=customer_company_sds_uuid,
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    assistant_log = crud.assistant_log.create(
        db=session, obj_in=assistant_log_in)
    res = copy.deepcopy(assistant_log)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_assistant_log_with_supervisor(worker_id) -> AssistantLog:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=supervisor_user_uuid,
        sds_id=customer_company_sds_uuid,
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    assistant_log = crud.assistant_log.create(
        db=session, obj_in=assistant_log_in)
    res = copy.deepcopy(assistant_log)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_assistant_log_with_manager(worker_id) -> AssistantLog:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=manager_user_uuid,
        sds_id=customer_company_sds_uuid,
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    assistant_log = crud.assistant_log.create(
        db=session, obj_in=assistant_log_in)
    res = copy.deepcopy(assistant_log)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_assistant_log_with_admin(worker_id) -> AssistantLog:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=super_user_uuid,
        sds_id=customer_company_sds_uuid,
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    assistant_log = crud.assistant_log.create(
        db=session, obj_in=assistant_log_in)
    res = copy.deepcopy(assistant_log)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_assistant_log_cross_check_admin(worker_id) -> AssistantLogCrossCheck:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    obj_in = schemas.assistant_log_cross_check.AssistantLogCrossCheckCreate(
        id=None,
        user_id=super_user_uuid,
        sds_id=customer_company_sds_uuid,
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    log = crud.assistant_log_cross_check.create(db=session, obj_in=obj_in)
    res = copy.deepcopy(log)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_assistant_log_cross_check(worker_id) -> AssistantLogCrossCheck:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    obj_in = schemas.assistant_log_cross_check.AssistantLogCrossCheckCreate(
        id=None,
        user_id=supervisor_user_uuid,
        sds_id=customer_company_sds_uuid,
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    log = crud.assistant_log_cross_check.create(db=session, obj_in=obj_in)
    res = copy.deepcopy(log)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_assistant_log_cross_check_comment(worker_id) -> AssistantLogCrossCheckComment:  # noqa E501
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    obj_in = schemas.assistant_log_cross_check.AssistantLogCrossCheckCreate(
        id=None,
        user_id=supervisor_user_uuid,
        sds_id=customer_company_sds_uuid,
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    assistant_log_cross_check = crud.assistant_log_cross_check.create(
        db=session, obj_in=obj_in
    )
    obj_in = schemas.assistant_log_cross_check_comment.AssistantLogCrossCheckCommentCreate(  # noqa E501
        id=None,
        user_id=supervisor_user_uuid,
        sds_id=customer_company_sds_uuid,
        assistant_log_cross_check_id=assistant_log_cross_check.id,
        comment="Test comment",
    )
    log = crud.assistant_log_cross_check_comment.create(
        db=session, obj_in=obj_in)
    res = copy.deepcopy(log)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_assistant_log_assort(worker_id) -> AssistantLogAssort:
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    assistant_log_assort_in = schemas.assistant_log_assort.AssistantLogAssortCreate(  # noqa E501
        id=None,
        user_id=assistant_user_uuid,
        sds_id=customer_company_sds_uuid,
        comment="Test comment",
    )
    assistant_log_assort = crud.assistant_log_assort.create(
        db=session, obj_in=assistant_log_assort_in
    )
    res = copy.deepcopy(assistant_log_assort)
    session.commit()
    return res


@pytest.fixture(scope="function")
def teardown_before_test(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()

    session.query(UserReanalysisComment).delete()

    session.query(DynamicListResult).delete()

    session.query(DynamicList).delete()

    session.query(AssistantLogAssort).delete()

    session.query(AssistantLogCannotAnalysis).delete()

    session.query(AssistantLogCrossCheckComment).delete()

    session.query(AssistantLogCrossCheck).delete()

    session.query(AssistantLog).delete()

    session.query(SdsSectionUpdatedByAi).delete()

    session.query(SdsType).delete()

    session.query(SdsSection15Cas).delete()

    session.query(SdsSection15Material).delete()

    session.query(SdsSection15).delete()

    session.query(SdsSection14).delete()

    session.query(SdsSection9BoilingPoint).delete()

    session.query(SdsSection9FlashPoint).delete()

    session.query(SdsSection9).delete()

    session.query(SdsSection8).delete()

    session.query(SdsSection8ACGIHCas).delete()

    session.query(SdsSection8ACGIHMaterial).delete()

    session.query(SdsSection8ACGIH).delete()

    session.query(SdsSection8DNELDMELCas).delete()

    session.query(SdsSection8DNELDMELMaterial).delete()

    session.query(SdsSection8DNELDMEL).delete()

    session.query(SdsSection8JSOHCas).delete()

    session.query(SdsSection8JSOHMaterial).delete()

    session.query(SdsSection8JSOH).delete()

    session.query(SdsSection3Cas).delete()

    session.query(SdsSection3Material).delete()

    session.query(SdsSection3).delete()

    session.query(SdsSection2Hazard).delete()

    session.query(SdsSection2).delete()

    session.query(SdsSection2Label).delete()

    session.query(SdsSection1Importer).delete()

    session.query(SdsSection1Manufacturer).delete()

    session.query(SdsProduct).delete()

    session.query(SdsDepartment).delete()

    session.query(SdsTag).delete()

    session.query(Tag).delete()

    session.query(Sds).delete()

    session.query(DepartmentUser).delete()

    session.query(Department).delete()

    session.query(User).delete()

    session.query(WhitelistIp).delete()

    session.query(Company).delete()

    session.commit()
    # アップデートしたらsession.close_all_sessions()に変更
    session.close_all()
    yield


@pytest.fixture(scope="function")
def teardown(worker_id):
    print(worker_id)
    yield
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    
    session.query(UserReanalysisComment).delete()

    session.query(DynamicListResult).delete()

    session.query(DynamicList).delete()

    session.query(AssistantLogAssort).delete()

    session.query(AssistantLogCannotAnalysis).delete()

    session.query(AssistantLogCrossCheckComment).delete()

    session.query(AssistantLogCrossCheck).delete()

    session.query(AssistantLog).delete()

    session.query(SdsSectionUpdatedByAi).delete()

    session.query(SdsType).delete()

    session.query(SdsSection15Cas).delete()

    session.query(SdsSection15Material).delete()

    session.query(SdsSection15).delete()

    session.query(SdsSection14).delete()

    session.query(SdsSection9BoilingPoint).delete()

    session.query(SdsSection9FlashPoint).delete()

    session.query(SdsSection9).delete()

    session.query(SdsSection8).delete()

    session.query(SdsSection8ACGIHCas).delete()

    session.query(SdsSection8ACGIHMaterial).delete()

    session.query(SdsSection8ACGIH).delete()

    session.query(SdsSection8DNELDMELCas).delete()

    session.query(SdsSection8DNELDMELMaterial).delete()

    session.query(SdsSection8DNELDMEL).delete()

    session.query(SdsSection8JSOHCas).delete()

    session.query(SdsSection8JSOHMaterial).delete()

    session.query(SdsSection8JSOH).delete()

    session.query(SdsSection3Cas).delete()

    session.query(SdsSection3Material).delete()

    session.query(SdsSection3).delete()

    session.query(SdsSection2Hazard).delete()

    session.query(SdsSection2).delete()

    session.query(SdsSection2Label).delete()

    session.query(SdsSection1Importer).delete()

    session.query(SdsSection1Manufacturer).delete()

    session.query(SdsProduct).delete()

    session.query(SdsDepartment).delete()

    session.query(SdsTag).delete()

    session.query(Tag).delete()

    session.query(Sds).delete()

    session.query(DepartmentUser).delete()

    session.query(Department).delete()

    session.query(User).delete()

    session.query(WhitelistIp).delete()

    session.query(Company).delete()

    session.commit()
    # アップデートしたらsession.close_all_sessions()に変更
    session.close_all()


@pytest.fixture(scope="function")
def mock_google_storage_upload_success(mocker):
    mocker.patch("app.crud.crud_storage.upload", return_value=None)
    yield


@pytest.fixture(scope="function")
def mock_google_storage_upload_fail(mocker):
    mocker.patch("app.crud.crud_storage.upload", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_get_signed_url_success(mocker):
    mocker.patch(
        "app.crud.crud_storage.get_signed_url", return_value=customer_company_sds_url,
    )
    yield


@pytest.fixture(scope="function")
def mock_get_signed_url_fail(mocker):
    mocker.patch("app.crud.crud_storage.get_signed_url", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_put_signed_url_success(mocker):
    mocker.patch(
        "app.crud.crud_storage.put_signed_url", return_value=customer_company_sds_url,
    )
    yield


@pytest.fixture(scope="function")
def mock_put_signed_url_fail(mocker):
    mocker.patch("app.crud.crud_storage.put_signed_url", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_get_file_success(mocker):
    mocker.patch("app.crud.crud_storage.get_file", return_value=b"success")
    yield


@pytest.fixture(scope="function")
def mock_get_file_fail(mocker):
    mocker.patch(
        "app.crud.crud_storage.get_file", side_effect=Exception,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_free_can_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=9,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_free_cannot_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=10,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_trial_100_can_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=99,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_trial_100_cannot_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=100,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_trial_300_can_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=299,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_trial_300_cannot_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=300,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_trial_500_can_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=499,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_trial_500_cannot_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=500,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_starter_can_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=999,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_starter_cannot_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=1000,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_starter_2500_can_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=2499,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_starter_2500_cannot_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=2500,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_growth_can_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=3999,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_growth_cannot_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=4000,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_growth_5000_can_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=4999,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_growth_5000_cannot_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=5000,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_growth_7500_can_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=7499,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_growth_7500_cannot_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=7500,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_business_can_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=9999,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_business_cannot_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=10000,
    )
    yield


@pytest.fixture(scope="function")
def mock_count_company_sdses_enterprise_can_upload(mocker):
    mocker.patch(
        "app.crud.sds.count_sdses", return_value=10000000,
    )
    yield


@pytest.fixture(scope="function")
def mock_slack_notification(mocker):
    mocker.patch(
        "requests.post", return_value=requests.models.Response(),
    )
    yield


@pytest.fixture(scope="function")
def mock_send_email(mocker):
    client = boto3.client(
        "ses",
        aws_access_key_id=settings.AWS_SES_ACCESS_KEY,
        aws_secret_access_key=settings.AWS_SES_SECRET_KEY,
        region_name=settings.AWS_SES_REGION,
    )

    response = {"MessageId": "test"}
    stubber = stub.Stubber(client)
    stubber.add_response(
        "send_raw_email", response,
    )
    stubber.activate()
    mocker.patch(
        "boto3.client", return_value=client,
    )
    yield


@pytest.fixture(scope="function")
def create_dynamic_lists(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    dynamic_list_in = schemas.DynamicListCreate(
        name="テスト",
        description="テスト",
        created_by="テスト",
        query="SELECT * FROM sds",
        company_id=customer_company_uuid,
    )
    dynamic_list = crud.dynamic_list.create(session, obj_in=dynamic_list_in)  # noqa: F841
    res = copy.deepcopy(dynamic_list)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_dynamic_lists_with_admin_company(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    dynamic_list_in = schemas.DynamicListCreate(
        name="テスト",
        description="テスト",
        created_by="テスト",
        query="SELECT * FROM sds",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
    )
    dynamic_list = crud.dynamic_list.create(session, obj_in=dynamic_list_in)  # noqa: F841
    res = copy.deepcopy(dynamic_list)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_dynamic_list_results(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    dynamic_list_in = schemas.DynamicListCreate(
        name="テスト",
        description="テスト",
        created_by="テスト",
        query="SELECT * FROM sds",
        company_id=customer_company_uuid,
    )
    dynamic_list = crud.dynamic_list.create(session, obj_in=dynamic_list_in)  # noqa: F841
    res = copy.deepcopy(dynamic_list)

    dynamic_list_result_in = schemas.DynamicListResultCreate(
        company_id=customer_company_uuid,
        dynamic_list_id=res.id,
        sds_id=customer_company_sds_uuid,
    )
    dynamic_list_result = crud.dynamic_list_result.create(session, obj_in=dynamic_list_result_in)  # noqa: F841
    res2 = copy.deepcopy(dynamic_list_result)
    session.commit()
    return res2


@pytest.fixture(scope="function")
def create_admin_departments(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    res = []
    department1_in = schemas.DepartmentCreate(
        name="第一テスト部",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
    )
    department1 = crud.department.create(session, obj_in=department1_in)
    department2_in = schemas.DepartmentCreate(
        name="第二テスト部",
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
    )
    department2 = crud.department.create(session, obj_in=department2_in)

    res.append(copy.deepcopy(department1))
    res.append(copy.deepcopy(department2))

    session.commit()
    return res


@pytest.fixture(scope="function")
def create_departments(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()
    res = []
    department1_in = schemas.DepartmentCreate(
        name="第一テスト部",
        company_id=customer_company_uuid,
    )
    department1 = crud.department.create(session, obj_in=department1_in)
    department2_in = schemas.DepartmentCreate(
        name="第二テスト部",
        company_id=customer_company_uuid,
    )
    department2 = crud.department.create(session, obj_in=department2_in)

    res.append(copy.deepcopy(department1))
    res.append(copy.deepcopy(department2))

    session.commit()
    return res


@pytest.fixture(scope="function")
def create_company_tags(worker_id):
    engine = create_engine(
        PostgresDsn.build(
            scheme="postgresql",
            user=os.getenv("SDS_SCAN_DB_USER_NAME"),
            password=os.getenv("SDS_SCAN_DB_PASSWORD"),
            host=os.getenv("SDS_SCAN_DB_HOST"),
            path=f"/app_test_{worker_id}",
        ),
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=-1,
    )
    session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = session_maker()

    tags = []
    for i in range(10):
        tag_in = schemas.TagCreate(
            company_id=customer_company_uuid,
            name=str(i),
        )
        tag = crud.tag.create(session, obj_in=tag_in)
        tags.append(copy.deepcopy(tag))
    obj_in = [
        schemas.sds_tag.SdsTagBase(
            company_id=customer_company_uuid,
            sds_id=customer_company_sds_uuid,
            tag_id=tag.id,
        )
        for tag in tags
    ]
    crud.sdsTag.update_tags(session, company_id=customer_company_uuid, sds_id=customer_company_sds_uuid, obj_in=obj_in)

    session.commit()
    return tags
