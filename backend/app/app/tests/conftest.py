import copy
import datetime
import os
from typing import Dict, Generator, List

import boto3
import pytest
import requests
from app import crud, schemas
from app.constant.constant import LIMITED_LOGIN_WEEKS
from app.constant.enum import LanguageId, PlanId, RoleId, StatusId
from app.core.config import settings
from app.db.session import SessionLocal
from app.main import app
from app.models.assistant_log import AssistantLog
from app.models.assistant_log_assort import AssistantLogAssort
from app.models.assistant_log_cannot_analysis import AssistantLogCannotAnalysis
from app.models.assistant_log_cross_check import AssistantLogCrossCheck
from app.models.assistant_log_cross_check_comment import \
    AssistantLogCrossCheckComment
from app.models.assistant_log_section8 import AssistantLogSection8
from app.models.company import Company
from app.models.dynamic_list import DynamicList
from app.models.dynamic_list_result import DynamicListResult
from app.models.sds import Sds
from app.models.sds_product import SdsProduct
from app.models.sds_section1 import (SdsSection1Importer,
                                     SdsSection1Manufacturer)
from app.models.sds_section2_ghs import (
    SdsSection2Ghs, SdsSection2GhsReproductiveToxicity,
    SdsSection2GhsToxicityRepeatedExposure,
    SdsSection2GhsToxicitySingleExposure)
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
from app.models.user import User
from app.models.whitelist_ip import WhitelistIp
from app.tests.constant.sds import sds_data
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
from app.tests.plugin.response import MockResponse
from app.tests.utils.user import authentication_token_from_email
from app.tests.utils.utils import get_superuser_token_headers
from botocore import stub
from fastapi.testclient import TestClient
from jose import jwt
from sqlalchemy import update
from sqlalchemy.orm import Session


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
def normal_user_token_headers(client: TestClient, db: Session,) -> Dict[str, str]:
    return authentication_token_from_email(
        client=client, email=customer_company_user_email, db=db
    )


@pytest.fixture(scope="function")
def assistant_user_token_headers(client: TestClient, db: Session,) -> Dict[str, str]:
    return authentication_token_from_email(
        client=client, email=assistant_user_email, db=db
    )


@pytest.fixture(scope="function")
def manager_user_token_headers(client: TestClient, db: Session,) -> Dict[str, str]:
    return authentication_token_from_email(
        client=client, email=manager_user_email, db=db
    )


@pytest.fixture(scope="function")
def supervisor_user_token_headers(client: TestClient, db: Session,) -> Dict[str, str]:
    return authentication_token_from_email(
        client=client, email=supervisor_user_email, db=db
    )


@pytest.fixture(scope="function")
def supervisor_user2_token_headers(client: TestClient, db: Session,) -> Dict[str, str]:
    return authentication_token_from_email(
        client=client, email=supervisor_user2_email, db=db
    )


@pytest.fixture(scope="function")
def assistant_user2_token_headers(client: TestClient, db: Session,) -> Dict[str, str]:
    return authentication_token_from_email(
        client=client, email=assistant_user2_email, db=db
    )


@pytest.fixture(scope="function")
def other_company_user_token_headers(
    client: TestClient, db: Session,
) -> Dict[str, str]:
    return authentication_token_from_email(
        client=client, email=other_customer_company_user_email, db=db
    )


@pytest.fixture(scope="function")
def language_detect_api_token_headers(
    client: TestClient, db: Session,
) -> Dict[str, str]:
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
def language_detect_api_wrong_token_headers(
    client: TestClient, db: Session,
) -> Dict[str, str]:
    access_token = "wrong_token"

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
    }
    return headers


@pytest.fixture(scope="function")
def create_superuser():
    session = SessionLocal()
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
def create_expired_unactivated_user():
    session = SessionLocal()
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

    two_weeks_ago = datetime.datetime.now() - datetime.timedelta(weeks=LIMITED_LOGIN_WEEKS)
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
def create_recent_unactivated_user():
    session = SessionLocal()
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
def create_admin_company():
    session = SessionLocal()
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
def create_admin_user():
    session = SessionLocal()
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
def create_deactivated_manager_user():
    session = SessionLocal()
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
def create_manager_user():
    session = SessionLocal()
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
def create_deactivated_supervisor_user():
    session = SessionLocal()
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
def create_supervisor_user():
    session = SessionLocal()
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
def create_supervisor_user2():
    session = SessionLocal()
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
def create_deactivated_assistant_user():
    session = SessionLocal()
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
def create_assistant_user():
    session = SessionLocal()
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
def create_assistant_user2():
    session = SessionLocal()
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
def create_company():
    session = SessionLocal()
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
def create_companies() -> List[Company]:
    session = SessionLocal()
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
def create_subscribed_free_company():
    session = SessionLocal()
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
def create_subscribed_starter_company():
    session = SessionLocal()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.STARTER,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_growth_company():
    session = SessionLocal()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.GROWTH,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_business_company():
    session = SessionLocal()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.BUSINESS,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_subscribed_enterprise_company():
    session = SessionLocal()
    company_in = schemas.CompanyCreate(
        name="株式会社Before Test",
        phone=customer_company_phone,
        customer_id=customer_company_customer_id,
        uuid=customer_company_uuid,
        plan_id=PlanId.ENTERPRISE,
        next_paid_at=datetime.datetime.fromtimestamp(1560000000),
        subscription_id=customer_company_subscription_id,
        subscribed_at=datetime.datetime.fromtimestamp(customer_company_subscribed_at,),
        renewed_at=datetime.datetime.fromtimestamp(customer_company_renewed_at,),
    )
    company = crud.company.create(session, obj_in=company_in)  # noqa: F841
    res = copy.deepcopy(company)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_deleted_company():
    session = SessionLocal()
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
def create_subscribed_free_other_company():
    session = SessionLocal()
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
def create_deactivate_user():
    session = SessionLocal()
    user_in = schemas.UserCreate(
        uuid=customer_company_user_uuid,
        first_name="緑谷出久",
        last_name="緑谷出久",
        middle_name="緑谷出久",
        password="password",
        email=customer_company_user_email,
        company_id=customer_company_uuid,
        role_id=RoleId.DEFAULT,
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
def create_user():
    session = SessionLocal()
    user_in = schemas.UserCreate(
        uuid=customer_company_user_uuid,
        first_name="緑谷出久",
        last_name="緑谷出久",
        middle_name="緑谷出久",
        password="password",
        email=customer_company_user_email,
        company_id=customer_company_uuid,
        role_id=RoleId.DEFAULT,
        phone=customer_company_user_phone,
        position=customer_company_user_position,
        department=customer_company_user_department,
        is_active=True,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_company_other_user():
    session = SessionLocal()
    user_in = schemas.UserCreate(
        uuid=customer_company_other_user_uuid,
        first_name=customer_company_other_user_name,
        last_name=customer_company_other_user_name,
        middle_name=customer_company_other_user_name,
        password="password",
        email=customer_company_other_user_email,
        company_id=customer_company_uuid,
        is_active=True,
        role_id=RoleId.DEFAULT,
        phone=customer_company_other_user_phone,
        position=customer_company_other_user_position,
        department=customer_company_other_user_department,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_other_company_user():
    session = SessionLocal()
    user_in = schemas.UserCreate(
        uuid=other_customer_company_user_uuid,
        first_name="緑谷出久",
        last_name="緑谷出久",
        middle_name="緑谷出久",
        password="password",
        email=other_customer_company_user_email,
        company_id=other_customer_company_uuid,
        is_active=True,
        role_id=RoleId.DEFAULT,
        phone=other_customer_company_user_phone,
        position=other_customer_company_user_position,
        department=other_customer_company_user_department,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_deleted_user():
    session = SessionLocal()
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
        role_id=RoleId.DEFAULT,
        phone=customer_company_user_phone,
        position=customer_company_user_position,
        department=customer_company_user_department,
    )
    user = crud.user.create(session, obj_in=user_in)  # noqa: F841
    res = copy.deepcopy(user)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_whitelist_ip():
    session = SessionLocal()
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
def create_sds_completed() -> Sds:
    session = SessionLocal()
    sds_in = schemas.sds.SdsCreate(
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.COMPLETED,
        note=customer_company_sds_note,
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="手のひら用消毒液",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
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
                sds_section2_ghs=schemas.sds_section2_ghs.SdsSection2GhsCreate(
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    explosives="",
                    flammable_gases="",
                    aerosols="",
                    oxidizing_gases="",
                    gases_under_pressure="",
                    flammable_liquids="",
                    flammable_solids="",
                    self_reactive="",
                    pyrophoric_liquids="",
                    pyrophoric_solids="",
                    self_heating="",
                    substances_and_mixtures="",
                    oxidizing_liquids="",
                    oxidizing_solids="",
                    organic_peroxides="",
                    corrosive_to_metals="",
                    desensitized_explosives="",
                    acute_toxicity_oral="",
                    acute_toxicity_dermal="",
                    acute_toxicity_inhalation_gases="",
                    acute_toxicity_inhalation_vapours="",
                    acute_toxicity_inhalation_dusts="",
                    acute_toxicity_inhalation_mists="",
                    skin_corrosion_irritation="",
                    serious_eye_damage_irritation="",
                    respiratory_sensitization="",
                    skin_sensitization="",
                    germ_cell_mutagenicity="",
                    carcinogenicity="",
                    aspiration_hazard="",
                    hazardous_to_the_aquatic_environment_acute="",
                    hazardous_to_the_aquatic_environment_long_term="",
                    hazardous_to_the_ozone_layer="",
                ),
                sds_section2_ghs_reproductive_toxicities=[],
                sds_section2_ghs_toxicity_repeated_exposures=[],
                sds_section2_ghs_toxicity_single_exposures=[],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition="単一製品",
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequarity_sign_min="<",
                            concentration_inequarity_sign_max="<",
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    cas_number="123-111-4444", deleted_at=None,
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
                        category_concentration="許容濃度の記載あり",
                        category_dust="第1種粉塵",
                        category_dust_respirable="吸引性粉塵・粉塵",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=None,
                                sds_section8_jsoh_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(
                                        sds_id=None,
                                        sds_section8_jsoh_material_id=None,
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
                        category_user="作業者",
                        category_term="Long-term",
                        category_dust_route="経皮 / Dermal",
                        category_measurement="Systemic",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                                sds_id=None,
                                sds_section8_dnel_dmel_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                        sds_id=None,
                                        sds_section8_dnel_dmel_material_id=None,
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
                        category="TLV-TWA",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                                sds_id=None,
                                sds_section8_acgih_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                        sds_id=None,
                                        sds_section8_acgih_material_id=None,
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
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                flash_point=f"{k}",
                                flash_point_unit=f"{k}",
                                flash_point_min=k,
                                flash_point_max=k,
                                flash_point_inequarity_sign_min=f"{k}",
                                flash_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                boiling_point=f"{k}",
                                boiling_point_unit=f"{k}",
                                boiling_point_min=k,
                                boiling_point_max=k,
                                boiling_point_inequarity_sign_min=f"{k}",
                                boiling_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                    )
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294", deleted_at=None,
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
def create_sds_processed() -> Sds:
    session = SessionLocal()
    sds_in = schemas.sds.SdsCreate(
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.PROCESSED,
        note=customer_company_sds_note,
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="手のひら用消毒液",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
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
                sds_section2_ghs=schemas.sds_section2_ghs.SdsSection2GhsCreate(
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    explosives="",
                    flammable_gases="",
                    aerosols="",
                    oxidizing_gases="",
                    gases_under_pressure="",
                    flammable_liquids="",
                    flammable_solids="",
                    self_reactive="",
                    pyrophoric_liquids="",
                    pyrophoric_solids="",
                    self_heating="",
                    substances_and_mixtures="",
                    oxidizing_liquids="",
                    oxidizing_solids="",
                    organic_peroxides="",
                    corrosive_to_metals="",
                    desensitized_explosives="",
                    acute_toxicity_oral="",
                    acute_toxicity_dermal="",
                    acute_toxicity_inhalation_gases="",
                    acute_toxicity_inhalation_vapours="",
                    acute_toxicity_inhalation_dusts="",
                    acute_toxicity_inhalation_mists="",
                    skin_corrosion_irritation="",
                    serious_eye_damage_irritation="",
                    respiratory_sensitization="",
                    skin_sensitization="",
                    germ_cell_mutagenicity="",
                    carcinogenicity="",
                    aspiration_hazard="",
                    hazardous_to_the_aquatic_environment_acute="",
                    hazardous_to_the_aquatic_environment_long_term="",
                    hazardous_to_the_ozone_layer="",
                ),
                sds_section2_ghs_reproductive_toxicities=[],
                sds_section2_ghs_toxicity_repeated_exposures=[],
                sds_section2_ghs_toxicity_single_exposures=[],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition="単一製品",
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequarity_sign_min="<",
                            concentration_inequarity_sign_max="<",
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    cas_number="123-111-4444", deleted_at=None,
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
                        category_concentration="許容濃度の記載あり",
                        category_dust="第1種粉塵",
                        category_dust_respirable="吸引性粉塵・粉塵",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=None,
                                sds_section8_jsoh_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(
                                        sds_id=None,
                                        sds_section8_jsoh_material_id=None,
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
                        category_user="作業者",
                        category_term="Long-term",
                        category_dust_route="経皮 / Dermal",
                        category_measurement="Systemic",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                                sds_id=None,
                                sds_section8_dnel_dmel_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                        sds_id=None,
                                        sds_section8_dnel_dmel_material_id=None,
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
                        category="TLV-TWA",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                                sds_id=None,
                                sds_section8_acgih_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                        sds_id=None,
                                        sds_section8_acgih_material_id=None,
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
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                flash_point=f"{k}",
                                flash_point_unit=f"{k}",
                                flash_point_min=k,
                                flash_point_max=k,
                                flash_point_inequarity_sign_min=f"{k}",
                                flash_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                boiling_point=f"{k}",
                                boiling_point_unit=f"{k}",
                                boiling_point_min=k,
                                boiling_point_max=k,
                                boiling_point_inequarity_sign_min=f"{k}",
                                boiling_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                    )
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294", deleted_at=None,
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
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_second_check_processing() -> Sds:
    session = SessionLocal()
    sds_in = schemas.sds.SdsCreate(
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.SECOND_CHECK_PROCESSING,
        note=customer_company_sds_note,
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="手のひら用消毒液",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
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
                sds_section2_ghs=schemas.sds_section2_ghs.SdsSection2GhsCreate(
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    explosives="",
                    flammable_gases="",
                    aerosols="",
                    oxidizing_gases="",
                    gases_under_pressure="",
                    flammable_liquids="",
                    flammable_solids="",
                    self_reactive="",
                    pyrophoric_liquids="",
                    pyrophoric_solids="",
                    self_heating="",
                    substances_and_mixtures="",
                    oxidizing_liquids="",
                    oxidizing_solids="",
                    organic_peroxides="",
                    corrosive_to_metals="",
                    desensitized_explosives="",
                    acute_toxicity_oral="",
                    acute_toxicity_dermal="",
                    acute_toxicity_inhalation_gases="",
                    acute_toxicity_inhalation_vapours="",
                    acute_toxicity_inhalation_dusts="",
                    acute_toxicity_inhalation_mists="",
                    skin_corrosion_irritation="",
                    serious_eye_damage_irritation="",
                    respiratory_sensitization="",
                    skin_sensitization="",
                    germ_cell_mutagenicity="",
                    carcinogenicity="",
                    aspiration_hazard="",
                    hazardous_to_the_aquatic_environment_acute="",
                    hazardous_to_the_aquatic_environment_long_term="",
                    hazardous_to_the_ozone_layer="",
                ),
                sds_section2_ghs_reproductive_toxicities=[],
                sds_section2_ghs_toxicity_repeated_exposures=[],
                sds_section2_ghs_toxicity_single_exposures=[],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition="単一製品",
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequarity_sign_min="<",
                            concentration_inequarity_sign_max="<",
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    cas_number="123-111-4444", deleted_at=None,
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
                        category_concentration="許容濃度の記載あり",
                        category_dust="第1種粉塵",
                        category_dust_respirable="吸引性粉塵・粉塵",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=None,
                                sds_section8_jsoh_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(
                                        sds_id=None,
                                        sds_section8_jsoh_material_id=None,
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
                        category_user="作業者",
                        category_term="Long-term",
                        category_dust_route="経皮 / Dermal",
                        category_measurement="Systemic",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                                sds_id=None,
                                sds_section8_dnel_dmel_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                        sds_id=None,
                                        sds_section8_dnel_dmel_material_id=None,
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
                        category="TLV-TWA",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                                sds_id=None,
                                sds_section8_acgih_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                        sds_id=None,
                                        sds_section8_acgih_material_id=None,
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
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                flash_point=f"{k}",
                                flash_point_unit=f"{k}",
                                flash_point_min=k,
                                flash_point_max=k,
                                flash_point_inequarity_sign_min=f"{k}",
                                flash_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                boiling_point=f"{k}",
                                boiling_point_unit=f"{k}",
                                boiling_point_min=k,
                                boiling_point_max=k,
                                boiling_point_inequarity_sign_min=f"{k}",
                                boiling_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                    )
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294", deleted_at=None,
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
def create_sdses_assort_done():
    session = SessionLocal()

    sds_in_list = [
        schemas.sds.SdsCreate(
            uuid=str(i),
            company_id=customer_company_uuid,
            deleted_at=None,
            name=customer_company_sds_name,
            replaced_name=customer_company_sds_name,
            timestamp=customer_company_sds_timestamp,
            updated_by=customer_company_user_uuid,
            published_at=datetime.date(2015, 4, 14),
            status_id=StatusId.ASSORT_DONE,
            note=customer_company_sds_note,
            sds_products=[
                schemas.sds_product.SdsProductCreate(
                    name=f"product_{str(i)}",
                    sds_id=str(i),
                    deleted_at=None,
                    sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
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
                    sds_section2_ghs_reproductive_toxicities=[],
                    sds_section2_ghs_toxicity_repeated_exposures=[],
                    sds_section2_ghs_toxicity_single_exposures=[],
                    sds_section3=schemas.sds_section3.SdsSection3Create(
                        id=0,
                        sds_id=str(i),
                        sds_product_id=0,
                        composition="単一製品",
                        material_list=[
                            schemas.sds_section3.SdsSection3MaterialCreate(
                                id=0,
                                sds_id=str(i),
                                sds_section3_id=0,
                                material_name="エタノール",
                                concentration="10% >",
                                encs_number="1234",
                                ishl_number="9876",
                                concentration_inequarity_sign_min="<",
                                concentration_inequarity_sign_max="<",
                                concentration_unit="%",
                                concentration_min=2.5,
                                concentration_max=90.5,
                                cas_list=[
                                    schemas.sds_section3.SdsSection3CasCreate(
                                        cas_number="123-111-4444", deleted_at=None,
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
                    sds_section2_ghs=schemas.sds_section2_ghs.SdsSection2GhsCreate(
                        sds_id=str(i),
                        sds_product_id=0,
                        deleted_at=None,
                        explosives="",
                        flammable_gases="",
                        aerosols="",
                        oxidizing_gases="",
                        gases_under_pressure="",
                        flammable_liquids="",
                        flammable_solids="",
                        self_reactive="",
                        pyrophoric_liquids="",
                        pyrophoric_solids="",
                        self_heating="",
                        substances_and_mixtures="",
                        oxidizing_liquids="",
                        oxidizing_solids="",
                        organic_peroxides="",
                        corrosive_to_metals="",
                        desensitized_explosives="",
                        acute_toxicity_oral="",
                        acute_toxicity_dermal="",
                        acute_toxicity_inhalation_gases="",
                        acute_toxicity_inhalation_vapours="",
                        acute_toxicity_inhalation_dusts="",
                        acute_toxicity_inhalation_mists="",
                        skin_corrosion_irritation="",
                        serious_eye_damage_irritation="",
                        respiratory_sensitization="",
                        skin_sensitization="",
                        germ_cell_mutagenicity="",
                        carcinogenicity="",
                        aspiration_hazard="",
                        hazardous_to_the_aquatic_environment_acute="",
                        hazardous_to_the_aquatic_environment_long_term="",
                        hazardous_to_the_ozone_layer="",
                    ),
                    sds_section8_jsoh_list=[
                        schemas.sds_section8.SdsSection8JSOHCreate(
                            sds_id=customer_company_sds_uuid,
                            sds_product_id=None,
                            category_concentration="許容濃度の記載あり",
                            category_dust="第1種粉塵",
                            category_dust_respirable="吸引性粉塵・粉塵",
                            concentration=200,
                            concentration_note="許容濃度の記載あり",
                            concentration_unit="ppm",
                            amount=20,
                            amount_note="許容濃度の記載あり",
                            amount_unit="mg/m3",
                            other="コメント",
                            material_list=[
                                schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                    sds_id=None,
                                    sds_section8_jsoh_id=None,
                                    material_name="エタノール",
                                    cas_list=[
                                        schemas.sds_section8.SdsSection8JSOHCasCreate(
                                            sds_id=None,
                                            sds_section8_jsoh_material_id=None,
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
                            category_user="作業者",
                            category_term="Long-term",
                            category_dust_route="経皮 / Dermal",
                            category_measurement="Systemic",
                            concentration=200,
                            concentration_note="許容濃度の記載あり",
                            concentration_unit="ppm",
                            amount=20,
                            amount_note="許容濃度の記載あり",
                            amount_unit="mg/m3",
                            other="その他",
                            material_list=[
                                schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                                    sds_id=None,
                                    sds_section8_dnel_dmel_id=None,
                                    material_name="エタノール",
                                    cas_list=[
                                        schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                            sds_id=None,
                                            sds_section8_dnel_dmel_material_id=None,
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
                            category="TLV-TWA",
                            concentration=200,
                            concentration_note="許容濃度の記載あり",
                            concentration_unit="ppm",
                            amount=20,
                            amount_note="許容濃度の記載あり",
                            amount_unit="mg/m3",
                            other="コメント",
                            material_list=[
                                schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                                    sds_id=None,
                                    sds_section8_acgih_id=None,
                                    material_name="エタノール",
                                    cas_list=[
                                        schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                            sds_id=None,
                                            sds_section8_acgih_material_id=None,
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
                            flash_point_list=[
                                schemas.sds_section9.SdsSection9FlashPointCreate(
                                    sds_id=customer_company_sds_uuid,
                                    sds_section9_id=0,
                                    flash_point=f"{k}",
                                    flash_point_unit=f"{k}",
                                    flash_point_min=k,
                                    flash_point_max=k,
                                    flash_point_inequarity_sign_min=f"{k}",
                                    flash_point_inequarity_sign_max=f"{k}",
                                    measurement_method=f"{k}",
                                )
                                for k in range(3)
                            ],
                            boiling_point_list=[
                                schemas.sds_section9.SdsSection9BoilingPointCreate(
                                    sds_id=customer_company_sds_uuid,
                                    sds_section9_id=0,
                                    boiling_point=f"{k}",
                                    boiling_point_unit=f"{k}",
                                    boiling_point_min=k,
                                    boiling_point_max=k,
                                    boiling_point_inequarity_sign_min=f"{k}",
                                    boiling_point_inequarity_sign_max=f"{k}",
                                    measurement_method=f"{k}",
                                )
                                for k in range(3)
                            ],
                        )
                    ],
                )
            ],
            sds_section8_list=[
                schemas.sds_section8.SdsSection8Create(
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
    sdses = crud.sds.create_bulk(session, list_obj_in=sds_in_list)  # noqa: F841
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
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sdses)

    return res


@pytest.fixture(scope="function")
def create_sds_assort() -> Sds:
    session = SessionLocal()
    sds_in = schemas.sds.SdsCreate(
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.ASSORT,
        note=customer_company_sds_note,
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="手のひら用消毒液",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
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
                    composition="単一製品",
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequarity_sign_min="<",
                            concentration_inequarity_sign_max="<",
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    cas_number="123-111-4444", deleted_at=None,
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
                sds_section2_ghs=schemas.sds_section2_ghs.SdsSection2GhsCreate(
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    explosives="",
                    flammable_gases="",
                    aerosols="",
                    oxidizing_gases="",
                    gases_under_pressure="",
                    flammable_liquids="",
                    flammable_solids="",
                    self_reactive="",
                    pyrophoric_liquids="",
                    pyrophoric_solids="",
                    self_heating="",
                    substances_and_mixtures="",
                    oxidizing_liquids="",
                    oxidizing_solids="",
                    organic_peroxides="",
                    corrosive_to_metals="",
                    desensitized_explosives="",
                    acute_toxicity_oral="",
                    acute_toxicity_dermal="",
                    acute_toxicity_inhalation_gases="",
                    acute_toxicity_inhalation_vapours="",
                    acute_toxicity_inhalation_dusts="",
                    acute_toxicity_inhalation_mists="",
                    skin_corrosion_irritation="",
                    serious_eye_damage_irritation="",
                    respiratory_sensitization="",
                    skin_sensitization="",
                    germ_cell_mutagenicity="",
                    carcinogenicity="",
                    aspiration_hazard="",
                    hazardous_to_the_aquatic_environment_acute="",
                    hazardous_to_the_aquatic_environment_long_term="",
                    hazardous_to_the_ozone_layer="",
                ),
                sds_section2_ghs_reproductive_toxicities=[
                    schemas.sds_section2_ghs.SdsSection2GhsReproductiveToxicityCreate(
                        sds_id=customer_company_sds_uuid, sds_product_id=0, text="-"
                    )
                ],
                sds_section2_ghs_toxicity_repeated_exposures=[
                    schemas.sds_section2_ghs.SdsSection2GhsToxicityRepeatedExposureCreate(
                        sds_id=customer_company_sds_uuid, sds_product_id=0, text="-"
                    )
                ],
                sds_section2_ghs_toxicity_single_exposures=[
                    schemas.sds_section2_ghs.SdsSection2GhsToxicitySingleExposureCreate(
                        sds_id=customer_company_sds_uuid, sds_product_id=0, text="-"
                    )
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_concentration="許容濃度の記載あり",
                        category_dust="第1種粉塵",
                        category_dust_respirable="吸引性粉塵・粉塵",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=None,
                                sds_section8_jsoh_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(
                                        sds_id=None,
                                        sds_section8_jsoh_material_id=None,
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
                        category_user="作業者",
                        category_term="Long-term",
                        category_dust_route="経皮 / Dermal",
                        category_measurement="Systemic",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                                sds_id=None,
                                sds_section8_dnel_dmel_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                        sds_id=None,
                                        sds_section8_dnel_dmel_material_id=None,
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
                        category="TLV-TWA",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                                sds_id=None,
                                sds_section8_acgih_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                        sds_id=None,
                                        sds_section8_acgih_material_id=None,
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
                        law="law",
                        regulation1="regulation1",
                        regulation2="regulation2",
                        regulation3="regulation3",
                        regulation4="regulation4",
                        regulation5="regulation5",
                        applicable=True,
                        material_list=[
                            schemas.sds_section15.SdsSection15MaterialCreate(
                                sds_id=None,
                                sds_section8_acgih_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section15.SdsSection15CasCreate(
                                        sds_id=None,
                                        sds_section8_acgih_material_id=None,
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
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                flash_point=f"{k}",
                                flash_point_unit=f"{k}",
                                flash_point_min=k,
                                flash_point_max=k,
                                flash_point_inequarity_sign_min=f"{k}",
                                flash_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                boiling_point=f"{k}",
                                boiling_point_unit=f"{k}",
                                boiling_point_min=k,
                                boiling_point_max=k,
                                boiling_point_inequarity_sign_min=f"{k}",
                                boiling_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                    ),
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                flash_point=f"{k}",
                                flash_point_unit=f"{k}",
                                flash_point_min=k,
                                flash_point_max=k,
                                flash_point_inequarity_sign_min=f"{k}",
                                flash_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                boiling_point=f"{k}",
                                boiling_point_unit=f"{k}",
                                boiling_point_min=k,
                                boiling_point_max=k,
                                boiling_point_inequarity_sign_min=f"{k}",
                                boiling_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                    ),
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294", deleted_at=None,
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
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )
    if sds is None:
        raise ValueError("sds is None")
    res = copy.deepcopy(sds)
    return res


@pytest.fixture(scope="function")
def create_sds_first_check_processing_nodata():
    session = SessionLocal()
    sds_in = schemas.sds.SdsCreate(
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        updated_by=customer_company_user_uuid,
        published_at=None,
        revised_at=None,
        status_id=StatusId.FIRST_CHECK_PROCESSING,
        note=customer_company_sds_note,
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
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_first_check_processing():
    session = SessionLocal()
    sds_in = schemas.sds.SdsCreate(
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.FIRST_CHECK_PROCESSING,
        note=customer_company_sds_note,
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="customer_company_sds_uuid",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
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
                sds_section2_ghs=schemas.sds_section2_ghs.SdsSection2GhsCreate(
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    explosives="",
                    flammable_gases="",
                    aerosols="",
                    oxidizing_gases="",
                    gases_under_pressure="",
                    flammable_liquids="",
                    flammable_solids="",
                    self_reactive="",
                    pyrophoric_liquids="",
                    pyrophoric_solids="",
                    self_heating="",
                    substances_and_mixtures="",
                    oxidizing_liquids="",
                    oxidizing_solids="",
                    organic_peroxides="",
                    corrosive_to_metals="",
                    desensitized_explosives="",
                    acute_toxicity_oral="",
                    acute_toxicity_dermal="",
                    acute_toxicity_inhalation_gases="",
                    acute_toxicity_inhalation_vapours="",
                    acute_toxicity_inhalation_dusts="",
                    acute_toxicity_inhalation_mists="",
                    skin_corrosion_irritation="",
                    serious_eye_damage_irritation="",
                    respiratory_sensitization="",
                    skin_sensitization="",
                    germ_cell_mutagenicity="",
                    carcinogenicity="",
                    aspiration_hazard="",
                    hazardous_to_the_aquatic_environment_acute="",
                    hazardous_to_the_aquatic_environment_long_term="",
                    hazardous_to_the_ozone_layer="",
                ),
                sds_section2_ghs_reproductive_toxicities=[],
                sds_section2_ghs_toxicity_repeated_exposures=[],
                sds_section2_ghs_toxicity_single_exposures=[],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition="単一製品",
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequarity_sign_min="<",
                            concentration_inequarity_sign_max="<",
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    cas_number="123-111-4444", deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_concentration="許容濃度の記載あり",
                        category_dust="第1種粉塵",
                        category_dust_respirable="吸引性粉塵・粉塵",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=None,
                                sds_section8_jsoh_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(
                                        sds_id=None,
                                        sds_section8_jsoh_material_id=None,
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
                        category_user="作業者",
                        category_term="Long-term",
                        category_dust_route="経皮 / Dermal",
                        category_measurement="Systemic",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                                sds_id=None,
                                sds_section8_dnel_dmel_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                        sds_id=None,
                                        sds_section8_dnel_dmel_material_id=None,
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
                        category="TLV-TWA",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                                sds_id=None,
                                sds_section8_acgih_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                        sds_id=None,
                                        sds_section8_acgih_material_id=None,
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
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                flash_point=f"{k}",
                                flash_point_unit=f"{k}",
                                flash_point_min=k,
                                flash_point_max=k,
                                flash_point_inequarity_sign_min=f"{k}",
                                flash_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                boiling_point=f"{k}",
                                boiling_point_unit=f"{k}",
                                boiling_point_min=k,
                                boiling_point_max=k,
                                boiling_point_inequarity_sign_min=f"{k}",
                                boiling_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                    )
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294", deleted_at=None,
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
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_first_check_done():
    session = SessionLocal()
    sds_in = schemas.sds.SdsCreate(
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.FIRST_CHECK_DONE,
        note=customer_company_sds_note,
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="customer_company_sds_uuid",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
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
                sds_section2_ghs=schemas.sds_section2_ghs.SdsSection2GhsCreate(
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    explosives="",
                    flammable_gases="",
                    aerosols="",
                    oxidizing_gases="",
                    gases_under_pressure="",
                    flammable_liquids="",
                    flammable_solids="",
                    self_reactive="",
                    pyrophoric_liquids="",
                    pyrophoric_solids="",
                    self_heating="",
                    substances_and_mixtures="",
                    oxidizing_liquids="",
                    oxidizing_solids="",
                    organic_peroxides="",
                    corrosive_to_metals="",
                    desensitized_explosives="",
                    acute_toxicity_oral="",
                    acute_toxicity_dermal="",
                    acute_toxicity_inhalation_gases="",
                    acute_toxicity_inhalation_vapours="",
                    acute_toxicity_inhalation_dusts="",
                    acute_toxicity_inhalation_mists="",
                    skin_corrosion_irritation="",
                    serious_eye_damage_irritation="",
                    respiratory_sensitization="",
                    skin_sensitization="",
                    germ_cell_mutagenicity="",
                    carcinogenicity="",
                    aspiration_hazard="",
                    hazardous_to_the_aquatic_environment_acute="",
                    hazardous_to_the_aquatic_environment_long_term="",
                    hazardous_to_the_ozone_layer="",
                ),
                sds_section2_ghs_reproductive_toxicities=[
                    schemas.sds_section2_ghs.SdsSection2GhsReproductiveToxicityCreate(
                        sds_id=customer_company_sds_uuid, sds_product_id=0, text="-"
                    )
                ],
                sds_section2_ghs_toxicity_repeated_exposures=[
                    schemas.sds_section2_ghs.SdsSection2GhsToxicityRepeatedExposureCreate(
                        sds_id=customer_company_sds_uuid, sds_product_id=0, text="-"
                    )
                ],
                sds_section2_ghs_toxicity_single_exposures=[
                    schemas.sds_section2_ghs.SdsSection2GhsToxicitySingleExposureCreate(
                        sds_id=customer_company_sds_uuid, sds_product_id=0, text="-"
                    )
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition="単一製品",
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequarity_sign_min="<",
                            concentration_inequarity_sign_max="<",
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    cas_number="123-111-4444", deleted_at=None,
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
                        category_concentration="許容濃度の記載あり",
                        category_dust="第1種粉塵",
                        category_dust_respirable="吸引性粉塵・粉塵",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=None,
                                sds_section8_jsoh_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(
                                        sds_id=None,
                                        sds_section8_jsoh_material_id=None,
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
                        category_user="作業者",
                        category_term="Long-term",
                        category_dust_route="経皮 / Dermal",
                        category_measurement="Systemic",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                                sds_id=None,
                                sds_section8_dnel_dmel_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                        sds_id=None,
                                        sds_section8_dnel_dmel_material_id=None,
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
                        category="TLV-TWA",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                                sds_id=None,
                                sds_section8_acgih_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                        sds_id=None,
                                        sds_section8_acgih_material_id=None,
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
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                flash_point=f"{k}",
                                flash_point_unit=f"{k}",
                                flash_point_min=k,
                                flash_point_max=k,
                                flash_point_inequarity_sign_min=f"{k}",
                                flash_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                boiling_point=f"{k}",
                                boiling_point_unit=f"{k}",
                                boiling_point_min=k,
                                boiling_point_max=k,
                                boiling_point_inequarity_sign_min=f"{k}",
                                boiling_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                    )
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294", deleted_at=None,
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
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_second_check_done() -> Sds:
    session = SessionLocal()
    sds_in = schemas.sds.SdsCreate(
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.SECOND_CHECK_DONE,
        note=customer_company_sds_note,
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="customer_company_sds_uuid",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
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
                sds_section2_ghs=schemas.sds_section2_ghs.SdsSection2GhsCreate(
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    explosives="",
                    flammable_gases="",
                    aerosols="",
                    oxidizing_gases="",
                    gases_under_pressure="",
                    flammable_liquids="",
                    flammable_solids="",
                    self_reactive="",
                    pyrophoric_liquids="",
                    pyrophoric_solids="",
                    self_heating="",
                    substances_and_mixtures="",
                    oxidizing_liquids="",
                    oxidizing_solids="",
                    organic_peroxides="",
                    corrosive_to_metals="",
                    desensitized_explosives="",
                    acute_toxicity_oral="",
                    acute_toxicity_dermal="",
                    acute_toxicity_inhalation_gases="",
                    acute_toxicity_inhalation_vapours="",
                    acute_toxicity_inhalation_dusts="",
                    acute_toxicity_inhalation_mists="",
                    skin_corrosion_irritation="",
                    serious_eye_damage_irritation="",
                    respiratory_sensitization="",
                    skin_sensitization="",
                    germ_cell_mutagenicity="",
                    carcinogenicity="",
                    aspiration_hazard="",
                    hazardous_to_the_aquatic_environment_acute="",
                    hazardous_to_the_aquatic_environment_long_term="",
                    hazardous_to_the_ozone_layer="",
                ),
                sds_section2_ghs_reproductive_toxicities=[
                    schemas.sds_section2_ghs.SdsSection2GhsReproductiveToxicityCreate(
                        sds_id=customer_company_sds_uuid, sds_product_id=0, text="-"
                    )
                ],
                sds_section2_ghs_toxicity_repeated_exposures=[
                    schemas.sds_section2_ghs.SdsSection2GhsToxicityRepeatedExposureCreate(
                        sds_id=customer_company_sds_uuid, sds_product_id=0, text="-"
                    )
                ],
                sds_section2_ghs_toxicity_single_exposures=[
                    schemas.sds_section2_ghs.SdsSection2GhsToxicitySingleExposureCreate(
                        sds_id=customer_company_sds_uuid, sds_product_id=0, text="-"
                    )
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    composition="単一成分",
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequarity_sign_min="<",
                            concentration_inequarity_sign_max="<",
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    cas_number="123-111-4444", deleted_at=None,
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
                        category_concentration="許容濃度の記載あり",
                        category_dust="第1種粉塵",
                        category_dust_respirable="吸引性粉塵・粉塵",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=None,
                                sds_section8_jsoh_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(
                                        sds_id=None,
                                        sds_section8_jsoh_material_id=None,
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
                        category_user="作業者",
                        category_term="Long-term",
                        category_dust_route="経皮 / Dermal",
                        category_measurement="Systemic",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                                sds_id=None,
                                sds_section8_dnel_dmel_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                        sds_id=None,
                                        sds_section8_dnel_dmel_material_id=None,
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
                        category="TLV-TWA",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                                sds_id=None,
                                sds_section8_acgih_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                        sds_id=None,
                                        sds_section8_acgih_material_id=None,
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
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                flash_point=f"{k}",
                                flash_point_unit=f"{k}",
                                flash_point_min=k,
                                flash_point_max=k,
                                flash_point_inequarity_sign_min=f"{k}",
                                flash_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                boiling_point=f"{k}",
                                boiling_point_unit=f"{k}",
                                boiling_point_min=k,
                                boiling_point_max=k,
                                boiling_point_inequarity_sign_min=f"{k}",
                                boiling_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                    ),
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                flash_point=f"{k}",
                                flash_point_unit=f"{k}",
                                flash_point_min=k,
                                flash_point_max=k,
                                flash_point_inequarity_sign_min=f"{k}",
                                flash_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                boiling_point=f"{k}",
                                boiling_point_unit=f"{k}",
                                boiling_point_min=k,
                                boiling_point_max=k,
                                boiling_point_inequarity_sign_min=f"{k}",
                                boiling_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                    ),
                ],
                sds_section15_list=[
                    schemas.sds_section15.SdsSection15Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        law="law",
                        regulation1="regulation1",
                        regulation2="regulation2",
                        regulation3="regulation3",
                        regulation4="regulation4",
                        regulation5="regulation5",
                        applicable=True,
                        material_list=[
                            schemas.sds_section15.SdsSection15MaterialCreate(
                                sds_id=None,
                                sds_section8_acgih_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section15.SdsSection15CasCreate(
                                        sds_id=None,
                                        sds_section8_acgih_material_id=None,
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
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294", deleted_at=None,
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
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_second_check_done2() -> Sds:
    session = SessionLocal()
    sds_in = schemas.sds.SdsCreate(
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        replaced_name=customer_company_sds_name,
        name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.SECOND_CHECK_DONE,
        note=customer_company_sds_note,
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="customer_company_sds_uuid",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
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
                sds_section2_ghs=schemas.sds_section2_ghs.SdsSection2GhsCreate(
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    explosives="",
                    flammable_gases="",
                    aerosols="",
                    oxidizing_gases="",
                    gases_under_pressure="",
                    flammable_liquids="",
                    flammable_solids="",
                    self_reactive="",
                    pyrophoric_liquids="",
                    pyrophoric_solids="",
                    self_heating="",
                    substances_and_mixtures="",
                    oxidizing_liquids="",
                    oxidizing_solids="",
                    organic_peroxides="",
                    corrosive_to_metals="",
                    desensitized_explosives="",
                    acute_toxicity_oral="",
                    acute_toxicity_dermal="",
                    acute_toxicity_inhalation_gases="",
                    acute_toxicity_inhalation_vapours="",
                    acute_toxicity_inhalation_dusts="",
                    acute_toxicity_inhalation_mists="",
                    skin_corrosion_irritation="",
                    serious_eye_damage_irritation="",
                    respiratory_sensitization="",
                    skin_sensitization="",
                    germ_cell_mutagenicity="",
                    carcinogenicity="",
                    aspiration_hazard="",
                    hazardous_to_the_aquatic_environment_acute="",
                    hazardous_to_the_aquatic_environment_long_term="",
                    hazardous_to_the_ozone_layer="",
                ),
                sds_section2_ghs_reproductive_toxicities=[
                    schemas.sds_section2_ghs.SdsSection2GhsReproductiveToxicityCreate(
                        sds_id=customer_company_sds_uuid, sds_product_id=0, text="-"
                    )
                ],
                sds_section2_ghs_toxicity_repeated_exposures=[
                    schemas.sds_section2_ghs.SdsSection2GhsToxicityRepeatedExposureCreate(
                        sds_id=customer_company_sds_uuid, sds_product_id=0, text="-"
                    )
                ],
                sds_section2_ghs_toxicity_single_exposures=[
                    schemas.sds_section2_ghs.SdsSection2GhsToxicitySingleExposureCreate(
                        sds_id=customer_company_sds_uuid, sds_product_id=0, text="-"
                    )
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    composition="単一成分",
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequarity_sign_min="<",
                            concentration_inequarity_sign_max="<",
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    cas_number="50-00-0", deleted_at=None,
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
                        category_concentration="許容濃度の記載あり",
                        category_dust="第1種粉塵",
                        category_dust_respirable="吸引性粉塵・粉塵",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=None,
                                sds_section8_jsoh_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(
                                        sds_id=None,
                                        sds_section8_jsoh_material_id=None,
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
                        category_user="作業者",
                        category_term="Long-term",
                        category_dust_route="経皮 / Dermal",
                        category_measurement="Systemic",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                                sds_id=None,
                                sds_section8_dnel_dmel_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                        sds_id=None,
                                        sds_section8_dnel_dmel_material_id=None,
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
                        category="TLV-TWA",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                                sds_id=None,
                                sds_section8_acgih_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                        sds_id=None,
                                        sds_section8_acgih_material_id=None,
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
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                flash_point=f"{k}",
                                flash_point_unit=f"{k}",
                                flash_point_min=k,
                                flash_point_max=k,
                                flash_point_inequarity_sign_min=f"{k}",
                                flash_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                boiling_point=f"{k}",
                                boiling_point_unit=f"{k}",
                                boiling_point_min=k,
                                boiling_point_max=k,
                                boiling_point_inequarity_sign_min=f"{k}",
                                boiling_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                    ),
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                flash_point=f"{k}",
                                flash_point_unit=f"{k}",
                                flash_point_min=k,
                                flash_point_max=k,
                                flash_point_inequarity_sign_min=f"{k}",
                                flash_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                boiling_point=f"{k}",
                                boiling_point_unit=f"{k}",
                                boiling_point_min=k,
                                boiling_point_max=k,
                                boiling_point_inequarity_sign_min=f"{k}",
                                boiling_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                    ),
                ],
                sds_section15_list=[
                    schemas.sds_section15.SdsSection15Create(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        law="law",
                        regulation1="regulation1",
                        regulation2="regulation2",
                        regulation3="regulation3",
                        regulation4="regulation4",
                        regulation5="regulation5",
                        applicable=True,
                        material_list=[
                            schemas.sds_section15.SdsSection15MaterialCreate(
                                sds_id=None,
                                sds_section8_acgih_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section15.SdsSection15CasCreate(
                                        sds_id=None,
                                        sds_section8_acgih_material_id=None,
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
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294", deleted_at=None,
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
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_analisys_processed():
    session = SessionLocal()
    sds_in = schemas.sds.SdsCreate(
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        updated_by=customer_company_user_uuid,
        published_at=datetime.date(2015, 4, 14),
        revised_at=datetime.date(2020, 4, 14),
        status_id=StatusId.PROCESSED,
        note=customer_company_sds_note,
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="customer_company_sds_uuid",
                sds_id=customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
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
                sds_section2_ghs=schemas.sds_section2_ghs.SdsSection2GhsCreate(
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    explosives="",
                    flammable_gases="",
                    aerosols="",
                    oxidizing_gases="",
                    gases_under_pressure="",
                    flammable_liquids="",
                    flammable_solids="",
                    self_reactive="",
                    pyrophoric_liquids="",
                    pyrophoric_solids="",
                    self_heating="",
                    substances_and_mixtures="",
                    oxidizing_liquids="",
                    oxidizing_solids="",
                    organic_peroxides="",
                    corrosive_to_metals="",
                    desensitized_explosives="",
                    acute_toxicity_oral="",
                    acute_toxicity_dermal="",
                    acute_toxicity_inhalation_gases="",
                    acute_toxicity_inhalation_vapours="",
                    acute_toxicity_inhalation_dusts="",
                    acute_toxicity_inhalation_mists="",
                    skin_corrosion_irritation="",
                    serious_eye_damage_irritation="",
                    respiratory_sensitization="",
                    skin_sensitization="",
                    germ_cell_mutagenicity="",
                    carcinogenicity="",
                    aspiration_hazard="",
                    hazardous_to_the_aquatic_environment_acute="",
                    hazardous_to_the_aquatic_environment_long_term="",
                    hazardous_to_the_ozone_layer="",
                ),
                sds_section2_ghs_reproductive_toxicities=[],
                sds_section2_ghs_toxicity_repeated_exposures=[],
                sds_section2_ghs_toxicity_single_exposures=[],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=customer_company_sds_uuid,
                    sds_product_id=0,
                    composition="単一成分",
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequarity_sign_min="<",
                            concentration_inequarity_sign_max="<",
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    cas_number="123-111-4444", deleted_at=None,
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
                        category_concentration="許容濃度の記載あり",
                        category_dust="第1種粉塵",
                        category_dust_respirable="吸引性粉塵・粉塵",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=None,
                                sds_section8_jsoh_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(
                                        sds_id=None,
                                        sds_section8_jsoh_material_id=None,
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
                        category_user="作業者",
                        category_term="Long-term",
                        category_dust_route="経皮 / Dermal",
                        category_measurement="Systemic",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                                sds_id=None,
                                sds_section8_dnel_dmel_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                        sds_id=None,
                                        sds_section8_dnel_dmel_material_id=None,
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
                        category="TLV-TWA",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                                sds_id=None,
                                sds_section8_acgih_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                        sds_id=None,
                                        sds_section8_acgih_material_id=None,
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
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                flash_point=f"{k}",
                                flash_point_unit=f"{k}",
                                flash_point_min=k,
                                flash_point_max=k,
                                flash_point_inequarity_sign_min=f"{k}",
                                flash_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                boiling_point=f"{k}",
                                boiling_point_unit=f"{k}",
                                boiling_point_min=k,
                                boiling_point_max=k,
                                boiling_point_inequarity_sign_min=f"{k}",
                                boiling_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                    )
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294", deleted_at=None,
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
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_sds_uploading():
    session = SessionLocal()
    sds_in = schemas.sds.SdsCreate(
        uuid=customer_company_sds_uuid,
        company_id=customer_company_uuid,
        deleted_at=None,
        name=customer_company_sds_name,
        replaced_name=customer_company_sds_name,
        timestamp=customer_company_sds_timestamp,
        updated_by=customer_company_user_uuid,
        published_at=None,
        revised_at=None,
        status_id=StatusId.UPLOADING,
        note=customer_company_sds_note,
        sds_products=[],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=customer_company_sds_uuid, un_number="1294", deleted_at=None,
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
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_other_company_sds_assort_done():
    session = SessionLocal()
    sds_in = schemas.sds.SdsCreate(
        uuid=other_customer_company_sds_uuid,
        company_id=other_customer_company_uuid,
        deleted_at=None,
        name=other_customer_company_sds_name,
        replaced_name=other_customer_company_sds_name,
        timestamp=other_customer_company_sds_timestamp,
        updated_by=other_customer_company_user_uuid,
        published_at=None,
        revised_at=None,
        status_id=StatusId.ASSORT_DONE,
        note=other_customer_company_sds_note,
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="product",
                sds_id=other_customer_company_sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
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
                    composition="単一成分",
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=other_customer_company_sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequarity_sign_min="<",
                            concentration_inequarity_sign_max="<",
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    cas_number="123-111-4444", deleted_at=None,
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
                sds_section2_ghs=schemas.sds_section2_ghs.SdsSection2GhsCreate(
                    sds_id=other_customer_company_sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    explosives="",
                    flammable_gases="",
                    aerosols="",
                    oxidizing_gases="",
                    gases_under_pressure="",
                    flammable_liquids="",
                    flammable_solids="",
                    self_reactive="",
                    pyrophoric_liquids="",
                    pyrophoric_solids="",
                    self_heating="",
                    substances_and_mixtures="",
                    oxidizing_liquids="",
                    oxidizing_solids="",
                    organic_peroxides="",
                    corrosive_to_metals="",
                    desensitized_explosives="",
                    acute_toxicity_oral="",
                    acute_toxicity_dermal="",
                    acute_toxicity_inhalation_gases="",
                    acute_toxicity_inhalation_vapours="",
                    acute_toxicity_inhalation_dusts="",
                    acute_toxicity_inhalation_mists="",
                    skin_corrosion_irritation="",
                    serious_eye_damage_irritation="",
                    respiratory_sensitization="",
                    skin_sensitization="",
                    germ_cell_mutagenicity="",
                    carcinogenicity="",
                    aspiration_hazard="",
                    hazardous_to_the_aquatic_environment_acute="",
                    hazardous_to_the_aquatic_environment_long_term="",
                    hazardous_to_the_ozone_layer="",
                ),
                sds_section2_ghs_reproductive_toxicities=[
                    schemas.sds_section2_ghs.SdsSection2GhsReproductiveToxicityCreate(
                        text="",
                        sds_id=other_customer_company_sds_uuid,
                        sds_product_id=None,
                    )
                ],
                sds_section2_ghs_toxicity_repeated_exposures=[
                    schemas.sds_section2_ghs.SdsSection2GhsToxicityRepeatedExposureCreate(
                        text="",
                        sds_id=other_customer_company_sds_uuid,
                        sds_product_id=None,
                    )
                ],
                sds_section2_ghs_toxicity_single_exposures=[
                    schemas.sds_section2_ghs.SdsSection2GhsToxicitySingleExposureCreate(
                        text="",
                        sds_id=other_customer_company_sds_uuid,
                        sds_product_id=None,
                    )
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=customer_company_sds_uuid,
                        sds_product_id=None,
                        category_concentration="許容濃度の記載あり",
                        category_dust="第1種粉塵",
                        category_dust_respirable="吸引性粉塵・粉塵",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=None,
                                sds_section8_jsoh_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(
                                        sds_id=None,
                                        sds_section8_jsoh_material_id=None,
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
                        category_user="作業者",
                        category_term="Long-term",
                        category_dust_route="経皮 / Dermal",
                        category_measurement="Systemic",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                                sds_id=None,
                                sds_section8_dnel_dmel_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                        sds_id=None,
                                        sds_section8_dnel_dmel_material_id=None,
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
                        category="TLV-TWA",
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                                sds_id=None,
                                sds_section8_acgih_id=None,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                        sds_id=None,
                                        sds_section8_acgih_material_id=None,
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
                        flash_point_list=[
                            schemas.sds_section9.SdsSection9FlashPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                flash_point=f"{k}",
                                flash_point_unit=f"{k}",
                                flash_point_min=k,
                                flash_point_max=k,
                                flash_point_inequarity_sign_min=f"{k}",
                                flash_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                        boiling_point_list=[
                            schemas.sds_section9.SdsSection9BoilingPointCreate(
                                sds_id=customer_company_sds_uuid,
                                sds_section9_id=0,
                                boiling_point=f"{k}",
                                boiling_point_unit=f"{k}",
                                boiling_point_min=k,
                                boiling_point_max=k,
                                boiling_point_inequarity_sign_min=f"{k}",
                                boiling_point_inequarity_sign_max=f"{k}",
                                measurement_method=f"{k}",
                            )
                            for k in range(3)
                        ],
                    )
                ],
            )
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                sds_id=customer_company_sds_uuid, skin_protection="あり",
            )
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=other_customer_company_sds_uuid, un_number="1294", deleted_at=None,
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
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )  # noqa: F841
    res = copy.deepcopy(sds)

    return res


@pytest.fixture(scope="function")
def create_assistant_log() -> AssistantLog:
    session = SessionLocal()
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=assistant_user_uuid,
        sds_id=customer_company_sds_uuid,
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    assistant_log = crud.assistant_log.create(db=session, obj_in=assistant_log_in)
    res = copy.deepcopy(assistant_log)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_assistant_log_with_supervisor() -> AssistantLog:
    session = SessionLocal()
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=supervisor_user_uuid,
        sds_id=customer_company_sds_uuid,
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    assistant_log = crud.assistant_log.create(db=session, obj_in=assistant_log_in)
    res = copy.deepcopy(assistant_log)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_assistant_log_with_manager() -> AssistantLog:
    session = SessionLocal()
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=manager_user_uuid,
        sds_id=customer_company_sds_uuid,
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    assistant_log = crud.assistant_log.create(db=session, obj_in=assistant_log_in)
    res = copy.deepcopy(assistant_log)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_assistant_log_with_admin() -> AssistantLog:
    session = SessionLocal()
    assistant_log_in = schemas.assistant_log.AssistantLogCreate(
        id=None,
        user_id=super_user_uuid,
        sds_id=customer_company_sds_uuid,
        started_at=datetime.datetime.now(),
        ended_at=None,
        deleted_at=None,
    )
    assistant_log = crud.assistant_log.create(db=session, obj_in=assistant_log_in)
    res = copy.deepcopy(assistant_log)
    session.commit()
    return res

@pytest.fixture(scope="function")
def create_assistant_log_cross_check_admin() -> AssistantLogCrossCheck:
    session = SessionLocal()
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
def create_assistant_log_cross_check() -> AssistantLogCrossCheck:
    session = SessionLocal()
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
def create_assistant_log_cross_check_comment() -> AssistantLogCrossCheckComment:
    session = SessionLocal()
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
    obj_in = schemas.assistant_log_cross_check_comment.AssistantLogCrossCheckCommentCreate(
        id=None,
        user_id=supervisor_user_uuid,
        sds_id=customer_company_sds_uuid,
        assistant_log_cross_check_id=assistant_log_cross_check.id,
        comment="Test comment",
    )
    log = crud.assistant_log_cross_check_comment.create(db=session, obj_in=obj_in)
    res = copy.deepcopy(log)
    session.commit()
    return res


@pytest.fixture(scope="function")
def create_assistant_log_assort() -> AssistantLogAssort:
    session = SessionLocal()
    assistant_log_assort_in = schemas.assistant_log_assort.AssistantLogAssortCreate(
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
def teardown_before_test():
    session = SessionLocal()
    session.query(DynamicListResult).delete()
    session.commit()

    session = SessionLocal()
    session.query(DynamicList).delete()
    session.commit()

    session = SessionLocal()
    session.query(AssistantLogSection8).delete()
    session.commit()

    session = SessionLocal()
    session.query(AssistantLogAssort).delete()
    session.commit()

    session = SessionLocal()
    session.query(AssistantLogCannotAnalysis).delete()
    session.commit()

    session = SessionLocal()
    session.query(AssistantLogCrossCheck).delete()
    session.commit()

    session = SessionLocal()
    session.query(AssistantLogCrossCheckComment).delete()
    session.commit()

    session = SessionLocal()
    session.query(AssistantLog).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsType).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection15Cas).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection15Material).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection15).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection14).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection9BoilingPoint).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection9FlashPoint).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection9).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8ACGIHCas).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8ACGIHMaterial).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8ACGIH).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8DNELDMELCas).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8DNELDMELMaterial).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8DNELDMEL).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8JSOHCas).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8JSOHMaterial).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8JSOH).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection3Cas).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection3Material).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection3).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection2GhsReproductiveToxicity).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection2GhsToxicityRepeatedExposure).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection2GhsToxicitySingleExposure).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection2Ghs).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection2Label).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection1Importer).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection1Manufacturer).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsProduct).delete()
    session.commit()

    session = SessionLocal()
    session.query(Sds).delete()
    session.commit()

    session = SessionLocal()
    session.query(User).delete()
    session.commit()

    session = SessionLocal()
    session.query(WhitelistIp).delete()
    session.commit()

    session = SessionLocal()
    session.query(Company).delete()

    session.commit()
    # アップデートしたらsession.close_all_sessions()に変更
    session.close_all()
    yield


@pytest.fixture(scope="function")
def teardown():
    yield
    session = SessionLocal()
    session.query(DynamicListResult).delete()
    session.commit()

    session = SessionLocal()
    session.query(DynamicList).delete()
    session.commit()

    session = SessionLocal()
    session.query(AssistantLogCrossCheckComment).delete()
    session.commit()
    session = SessionLocal()
    session.query(AssistantLogSection8).delete()
    session.commit()
    session = SessionLocal()
    session.query(AssistantLogAssort).delete()
    session.commit()

    session = SessionLocal()
    session.query(AssistantLogCannotAnalysis).delete()
    session.commit()

    session = SessionLocal()
    session.query(AssistantLogCrossCheck).delete()
    session.commit()

    session = SessionLocal()
    session.query(AssistantLog).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsType).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection1Importer).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection1Manufacturer).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection15Cas).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection15Material).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection15).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection14).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection9BoilingPoint).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection9FlashPoint).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection9).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8ACGIHCas).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8ACGIHMaterial).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8ACGIH).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8DNELDMELCas).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8DNELDMELMaterial).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8DNELDMEL).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8JSOHCas).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8JSOHMaterial).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection8JSOH).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection3Cas).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection3Material).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection3).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection2GhsReproductiveToxicity).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection2GhsToxicityRepeatedExposure).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection2GhsToxicitySingleExposure).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection2Ghs).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsSection2Label).delete()
    session.commit()

    session = SessionLocal()
    session.query(SdsProduct).delete()
    session.commit()

    session = SessionLocal()
    session.query(Sds).delete()
    session.commit()

    session = SessionLocal()
    session.query(WhitelistIp).delete()
    session.commit()

    session = SessionLocal()
    session.query(User).delete()
    session.commit()

    session = SessionLocal()
    session.query(Company).delete()

    session.commit()
    # アップデートしたらsession.close_all_sessions()に変更
    session.close_all()


@pytest.fixture(scope="function")
def mock_stripe_promotion_show_success(mocker):
    mocker.patch(
        "stripe.PromotionCode.retrieve",
        return_value={
            "id": "promo_1LazjyFfyrzQ8SuG1Pum08LL",
            "object": "promotion_code",
            "active": True,
            "code": "SDSSCANTHREE",
            "coupon": {
                "id": "vHIrhKLn",
                "object": "coupon",
                "amount_off": None,
                "created": 1661509578,
                "currency": None,
                "duration": "repeating",
                "duration_in_months": 3,
                "livemode": False,
                "max_redemptions": None,
                "metadata": {},
                "name": "3ヶ月無料キャンペーン",
                "percent_off": 100.0,
                "redeem_by": None,
                "times_redeemed": 4,
                "valid": True,
            },
            "created": 1661509578,
            "customer": None,
            "expires_at": None,
            "livemode": False,
            "max_redemptions": None,
            "metadata": {},
            "restrictions": {
                "first_time_transaction": False,
                "minimum_amount": None,
                "minimum_amount_currency": None,
            },
            "times_redeemed": 1,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_promotion_show_fail(mocker):
    mocker.patch("stripe.PromotionCode.retrieve", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_promotion_index_success(mocker):
    mocker.patch(
        "stripe.PromotionCode.list",
        return_value={
            "object": "list",
            "url": "/v1/promotion_codes",
            "has_more": False,
            "data": [
                {
                    "id": "promo_1LazjyFfyrzQ8SuG1Pum08LL",
                    "object": "promotion_code",
                    "active": True,
                    "code": "SDSSCANTHREE",
                    "coupon": {
                        "id": "vHIrhKLn",
                        "object": "coupon",
                        "amount_off": None,
                        "created": 1661509578,
                        "currency": None,
                        "duration": "repeating",
                        "duration_in_months": 3,
                        "livemode": False,
                        "max_redemptions": None,
                        "metadata": {},
                        "name": "3ヶ月無料キャンペーン",
                        "percent_off": 100.0,
                        "redeem_by": None,
                        "times_redeemed": 4,
                        "valid": True,
                    },
                    "created": 1661509578,
                    "customer": None,
                    "expires_at": None,
                    "livemode": False,
                    "max_redemptions": None,
                    "metadata": {},
                    "restrictions": {
                        "first_time_transaction": False,
                        "minimum_amount": None,
                        "minimum_amount_currency": None,
                    },
                    "times_redeemed": 1,
                },
            ],
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_promotion_index_empty(mocker):
    mocker.patch(
        "stripe.PromotionCode.list",
        return_value={
            "object": "list",
            "url": "/v1/promotion_codes",
            "has_more": False,
            "data": [],
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_promotion_index_fail(mocker):
    mocker.patch("stripe.PromotionCode.list", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_payment_methods_index_success(mocker):
    mocker.patch(
        "stripe.Customer.list_payment_methods",
        return_value={
            "object": "list",
            "data": [
                {
                    "id": "card_1LcScZFfyrzQ8SuGoHDFOZSl",
                    "object": "payment_method",
                    "billing_details": {
                        "address": {
                            "city": None,
                            "country": None,
                            "line1": None,
                            "line2": None,
                            "postal_code": None,
                            "state": None,
                        },
                        "email": None,
                        "name": None,
                        "phone": None,
                    },
                    "card": {
                        "brand": "visa",
                        "checks": {
                            "address_line1_check": None,
                            "address_postal_code_check": None,
                            "cvc_check": "pass",
                        },
                        "country": "US",
                        "exp_month": 1,
                        "exp_year": 2023,
                        "fingerprint": "bGrjqbD7Q4f5Scsr",
                        "funding": "credit",
                        "generated_from": None,
                        "last4": "4242",
                        "networks": {"available": ["visa"], "preferred": None},
                        "three_d_secure_usage": {"supported": True},
                        "wallet": None,
                    },
                    "created": 1661858923,
                    "customer": customer_company_customer_id,
                    "livemode": False,
                    "metadata": {},
                    "type": "card",
                }
            ],
            "has_more": False,
            "url": f"""
                /v1/customers/{customer_company_customer_id}/payment_methods
            """,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_payment_methods_index_success_empty(mocker):
    mocker.patch(
        "stripe.Customer.list_payment_methods",
        return_value={
            "object": "list",
            "data": [],
            "has_more": False,
            "url": f"""
                /v1/customers/{customer_company_customer_id}/payment_methods
            """,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_payment_methods_index_fail(mocker):
    mocker.patch("stripe.Customer.list_payment_methods", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_payment_methods_delete_success(mocker):
    mocker.patch(
        "stripe.PaymentMethod.detach",
        return_value={
            "object": "list",
            "url": f"/v1/customers/{customer_company_customer_id}/payment_methods",
            "has_more": False,
            "data": [
                {
                    "id": customer_company_payment_method_id,
                    "object": "payment_method",
                    "billing_details": {
                        "address": {
                            "city": None,
                            "country": None,
                            "line1": None,
                            "line2": None,
                            "postal_code": None,
                            "state": None,
                        },
                        "email": None,
                        "name": None,
                        "phone": None,
                    },
                    "card": {
                        "brand": "visa",
                        "checks": {
                            "address_line1_check": None,
                            "address_postal_code_check": None,
                            "cvc_check": None,
                        },
                        "country": "US",
                        "exp_month": 8,
                        "exp_year": 2020,
                        "fingerprint": "ToHYmf7a2XsdFcWd",
                        "funding": "credit",
                        "generated_from": None,
                        "last4": "4242",
                        "networks": {"available": ["visa"], "preferred": None},
                        "three_d_secure_usage": {"supported": True},
                        "wallet": None,
                    },
                    "created": 1556596978,
                    "customer": None,
                    "livemode": False,
                    "metadata": {},
                    "type": "card",
                },
            ],
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_price_show_success(mocker):
    mocker.patch(
        "stripe.Price.retrieve",
        return_value={
            "id": "price_1LbwXcFfyrzQ8SuGjspcnKsq",
            "object": "price",
            "active": True,
            "billing_scheme": "per_unit",
            "created": 1661735608,
            "currency": "jpy",
            "custom_unit_amount": None,
            "livemode": False,
            "lookup_key": None,
            "metadata": {},
            "nickname": None,
            "product": "prod_MKblHmJPXIj8xo",
            "recurring": {
                "aggregate_usage": None,
                "interval": "day",
                "interval_count": 1,
                "trial_period_days": None,
                "usage_type": "licensed",
            },
            "tax_behavior": "inclusive",
            "tiers_mode": None,
            "transform_quantity": None,
            "type": "recurring",
            "unit_amount": 100000,
            "unit_amount_decimal": "100000",
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_price_show_fail(mocker):
    mocker.patch("stripe.Price.retrieve", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_checkout_create_success(mocker):
    mocker.patch(
        "stripe.checkout.Session.create",
        return_value={
            "id": """
                cs_test_a18DU8CQPsAGmjO6SccOhe6iGPoRkYOy82TujlkekGMWzfYgDnk8mgQRYF
            """,
            "object": "checkout.session",
            "after_expiration": None,
            "allow_promotion_codes": None,
            "amount_subtotal": None,
            "amount_total": None,
            "automatic_tax": {"enabled": False, "status": None},
            "billing_address_collection": None,
            "cancel_url": "https://example.com/cancel",
            "client_reference_id": None,
            "consent": None,
            "consent_collection": None,
            "currency": None,
            "customer": None,
            "customer_creation": None,
            "customer_details": None,
            "customer_email": None,
            "expires_at": 1661993540,
            "livemode": False,
            "locale": None,
            "metadata": {},
            "mode": "payment",
            "payment_intent": "pi_1EUnBEF5IfL0eXz99dkRR60n",
            "payment_link": None,
            "payment_method_collection": None,
            "payment_method_options": {},
            "payment_method_types": ["card"],
            "payment_status": "unpaid",
            "phone_number_collection": {"enabled": False},
            "recovered_from": None,
            "setup_intent": None,
            "shipping_address_collection": None,
            "shipping_cost": None,
            "shipping_details": None,
            "shipping_options": [],
            "status": "expired",
            "submit_type": None,
            "subscription": None,
            "success_url": "https://example.com/success",
            "total_details": None,
            "url": """
                https://checkout.stripe.com/pay/9e55825e-75b5-c112-03d2-c84759e21f5a
            """,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_checkout_create_fail(mocker):
    mocker.patch("stripe.checkout.Session.create", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_customer_show_success(mocker):
    mocker.patch(
        "stripe.Customer.retrieve",
        return_value={
            "id": customer_company_customer_id,
            "object": "customer",
            "address": None,
            "balance": 0,
            "created": 1661489533,
            "currency": "jpy",
            "default_currency": "jpy",
            "default_source": None,
            "delinquent": False,
            "description": "株式会社NEC",
            "discount": None,
            "email": "f-oda+nec@good-mgr.com",
            "invoice_prefix": "261FA0B7",
            "invoice_settings": {
                "custom_fields": None,
                "default_payment_method": None,
                "footer": None,
                "rendering_options": None,
            },
            "livemode": False,
            "metadata": {"company_id": "f0621622-209d-7369-2f9d-66fd1d815b3f"},
            "name": "株式会社NEC",
            "next_invoice_sequence": 1,
            "phone": None,
            "preferred_locales": [],
            "shipping": None,
            "tax_exempt": "none",
            "test_clock": None,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_customer_show_fail(mocker):
    mocker.patch("stripe.Customer.retrieve", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_customer_create_success(mocker):
    mocker.patch(
        "stripe.Customer.create",
        return_value={
            "id": customer_company_customer_id,
            "object": "customer",
            "address": None,
            "balance": 0,
            "created": 1661489533,
            "currency": None,
            "default_currency": None,
            "default_source": None,
            "delinquent": False,
            "description": "株式会社NEC",
            "discount": None,
            "email": "f-oda+nec@good-mgr.com",
            "invoice_prefix": "261FA0B7",
            "invoice_settings": {
                "custom_fields": None,
                "default_payment_method": None,
                "footer": None,
                "rendering_options": None,
            },
            "livemode": False,
            "metadata": {"company_id": "f0621622-209d-7369-2f9d-66fd1d815b3f"},
            "name": "株式会社NEC",
            "next_invoice_sequence": 1,
            "phone": None,
            "preferred_locales": [],
            "shipping": None,
            "tax_exempt": "none",
            "test_clock": None,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_customer_create_fail(mocker):
    mocker.patch("stripe.Customer.create", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_customer_update_success(mocker):
    mocker.patch(
        "stripe.Customer.modify",
        return_value={
            "id": customer_company_customer_id,
            "object": "customer",
            "address": {
                "city": "中野区",
                "country": "JP",
                "line1": "新井1-3-3-601",
                "line2": "",
                "postal_code": "165-0026",
                "state": "東京都",
            },
            "balance": 0,
            "created": 1662031680,
            "currency": "jpy",
            "default_currency": "jpy",
            "default_source": "card_1LcScZFfyrzQ8SuGoHDFOZSl",
            "delinquent": False,
            "description": "株式会社BIGBANG",
            "discount": None,
            "email": "f-oda+bigbang@good-mgr.com",
            "invoice_prefix": "4FFDF68D",
            "invoice_settings": {
                "custom_fields": None,
                "default_payment_method": None,
                "footer": None,
                "rendering_options": None,
            },
            "livemode": False,
            "metadata": {},
            "name": "株式会社BIGBANG",
            "next_invoice_sequence": 2,
            "phone": "+81132321213213",
            "preferred_locales": [],
            "shipping": None,
            "tax_exempt": "none",
            "test_clock": "clock_1LcScFFfyrzQ8SuGHGByPLf9",
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_customer_update_fail(mocker):
    mocker.patch("stripe.Customer.modify", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_customer_delete_success(mocker):
    mocker.patch(
        "stripe.Customer.delete",
        return_value={
            "id": customer_company_customer_id,
            "object": "customer",
            "deleted": True,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_customer_delete_fail(mocker):
    mocker.patch("stripe.Customer.delete", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_show_success(mocker):
    mocker.patch(
        "stripe.Subscription.retrieve",
        return_value={
            "id": customer_company_subscription_id,
            "object": "subscription",
            "application": None,
            "application_fee_percent": None,
            "automatic_tax": {"enabled": False},
            "billing_cycle_anchor": 1661327447,
            "billing_thresholds": None,
            "cancel_at": None,
            "cancel_at_period_end": False,
            "canceled_at": 1661386887,
            "collection_method": "charge_automatically",
            "created": 1661327447,
            "currency": "jpy",
            "current_period_end": 1664005847,
            "current_period_start": 1661327447,
            "customer": customer_company_customer_id,
            "days_until_due": None,
            "default_payment_method": customer_company_payment_method_id,
            "default_source": None,
            "default_tax_rates": [],
            "description": None,
            "discount": None,
            "ended_at": 1661386887,
            "items": {
                "object": "list",
                "data": [
                    {
                        "id": "si_MIq2dR4lTjJj5v",
                        "object": "subscription_item",
                        "billing_thresholds": None,
                        "created": 1661327448,
                        "metadata": {},
                        "price": {
                            "id": "price_1LWtQpFfyrzQ8SuGeU1VN2Zf",
                            "object": "price",
                            "active": False,
                            "billing_scheme": "per_unit",
                            "created": 1660532015,
                            "currency": "jpy",
                            "custom_unit_amount": None,
                            "livemode": False,
                            "lookup_key": None,
                            "metadata": {},
                            "nickname": None,
                            "product": "prod_MDB3FbJctb56zp",
                            "recurring": {
                                "aggregate_usage": None,
                                "interval": "month",
                                "interval_count": 1,
                                "usage_type": "licensed",
                            },
                            "tax_behavior": "inclusive",
                            "tiers_mode": None,
                            "transform_quantity": None,
                            "type": "recurring",
                            "unit_amount": 150000,
                            "unit_amount_decimal": "150000",
                        },
                        "quantity": 1,
                        "subscription": customer_company_subscription_id,
                        "tax_rates": [],
                    }
                ],
                "has_more": False,
                "url": f"""
                    /v1/subscription_items?subscription={customer_company_subscription_id}
                """,
            },
            "latest_invoice": "in_1LaEMNFfyrzQ8SuG6CJuSjhQ",
            "livemode": False,
            "metadata": {},
            "next_pending_invoice_item_invoice": None,
            "pause_collection": None,
            "payment_settings": {
                "payment_method_options": None,
                "payment_method_types": None,
                "save_default_payment_method": "off",
            },
            "pending_invoice_item_interval": None,
            "pending_setup_intent": None,
            "pending_update": None,
            "schedule": customer_company_subscription_schedule_id,
            "start_date": 1661327447,
            "status": "canceled",
            "test_clock": None,
            "transfer_data": None,
            "trial_end": None,
            "trial_start": None,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_show_fail(mocker):
    mocker.patch("stripe.Subscription.retrieve", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_create_success(mocker):
    mocker.patch(
        "stripe.Subscription.create",
        return_value={
            "id": customer_company_subscription_id,
            "object": "subscription",
            "application": None,
            "application_fee_percent": None,
            "automatic_tax": {"enabled": False},
            "billing_cycle_anchor": 1661327447,
            "billing_thresholds": None,
            "cancel_at": None,
            "cancel_at_period_end": False,
            "canceled_at": 1661386887,
            "collection_method": "charge_automatically",
            "created": 1661327447,
            "currency": "jpy",
            "current_period_end": 1664005847,
            "current_period_start": 1661327447,
            "customer": customer_company_customer_id,
            "days_until_due": None,
            "default_payment_method": customer_company_payment_method_id,
            "default_source": None,
            "default_tax_rates": [],
            "description": None,
            "discount": None,
            "ended_at": 1661386887,
            "items": {
                "object": "list",
                "data": [
                    {
                        "id": "si_MIq2dR4lTjJj5v",
                        "object": "subscription_item",
                        "billing_thresholds": None,
                        "created": 1661327448,
                        "metadata": {},
                        "price": {
                            "id": "price_1LWtQpFfyrzQ8SuGeU1VN2Zf",
                            "object": "price",
                            "active": False,
                            "billing_scheme": "per_unit",
                            "created": 1660532015,
                            "currency": "jpy",
                            "custom_unit_amount": None,
                            "livemode": False,
                            "lookup_key": None,
                            "metadata": {},
                            "nickname": None,
                            "product": "prod_MDB3FbJctb56zp",
                            "recurring": {
                                "aggregate_usage": None,
                                "interval": "month",
                                "interval_count": 1,
                                "usage_type": "licensed",
                            },
                            "tax_behavior": "inclusive",
                            "tiers_mode": None,
                            "transform_quantity": None,
                            "type": "recurring",
                            "unit_amount": 150000,
                            "unit_amount_decimal": "150000",
                        },
                        "quantity": 1,
                        "subscription": customer_company_subscription_id,
                        "tax_rates": [],
                    }
                ],
                "has_more": False,
                "url": f"""
                    /v1/subscription_items?subscription={customer_company_subscription_id}
                """,
            },
            "latest_invoice": "in_1LaEMNFfyrzQ8SuG6CJuSjhQ",
            "livemode": False,
            "metadata": {},
            "next_pending_invoice_item_invoice": None,
            "pause_collection": None,
            "payment_settings": {
                "payment_method_options": None,
                "payment_method_types": None,
                "save_default_payment_method": "off",
            },
            "pending_invoice_item_interval": None,
            "pending_setup_intent": None,
            "pending_update": None,
            "schedule": customer_company_subscription_schedule_id,
            "start_date": 1661327447,
            "status": "active",
            "test_clock": None,
            "transfer_data": None,
            "trial_end": None,
            "trial_start": None,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_create_fail(mocker):
    mocker.patch("stripe.Subscription.create", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_update_success(mocker):
    mocker.patch(
        "stripe.Subscription.modify",
        return_value={
            "id": customer_company_subscription_id,
            "object": "subscription",
            "application": None,
            "application_fee_percent": None,
            "automatic_tax": {"enabled": False},
            "billing_cycle_anchor": 1661327447,
            "billing_thresholds": None,
            "cancel_at": None,
            "cancel_at_period_end": False,
            "canceled_at": 1661386887,
            "collection_method": "charge_automatically",
            "created": 1661327447,
            "currency": "jpy",
            "current_period_end": 1664005847,
            "current_period_start": 1661327447,
            "customer": customer_company_customer_id,
            "days_until_due": None,
            "default_payment_method": customer_company_payment_method_id,
            "default_source": None,
            "default_tax_rates": [],
            "description": None,
            "discount": None,
            "ended_at": 1661386887,
            "items": {
                "object": "list",
                "data": [
                    {
                        "id": "si_MIq2dR4lTjJj5v",
                        "object": "subscription_item",
                        "billing_thresholds": None,
                        "created": 1661327448,
                        "metadata": {},
                        "price": {
                            "id": "price_1LWtQpFfyrzQ8SuGeU1VN2Zf",
                            "object": "price",
                            "active": False,
                            "billing_scheme": "per_unit",
                            "created": 1660532015,
                            "currency": "jpy",
                            "custom_unit_amount": None,
                            "livemode": False,
                            "lookup_key": None,
                            "metadata": {},
                            "nickname": None,
                            "product": "prod_MDB3FbJctb56zp",
                            "recurring": {
                                "aggregate_usage": None,
                                "interval": "month",
                                "interval_count": 1,
                                "usage_type": "licensed",
                            },
                            "tax_behavior": "inclusive",
                            "tiers_mode": None,
                            "transform_quantity": None,
                            "type": "recurring",
                            "unit_amount": 150000,
                            "unit_amount_decimal": "150000",
                        },
                        "quantity": 1,
                        "subscription": customer_company_subscription_id,
                        "tax_rates": [],
                    }
                ],
                "has_more": False,
                "url": f"""
                    /v1/subscription_items?subscription={customer_company_subscription_id}
                """,
            },
            "latest_invoice": "in_1LaEMNFfyrzQ8SuG6CJuSjhQ",
            "livemode": False,
            "metadata": {"order_id": "6735"},
            "next_pending_invoice_item_invoice": None,
            "pause_collection": None,
            "payment_settings": {
                "payment_method_options": None,
                "payment_method_types": None,
                "save_default_payment_method": "off",
            },
            "pending_invoice_item_interval": None,
            "pending_setup_intent": None,
            "pending_update": None,
            "schedule": customer_company_subscription_schedule_id,
            "start_date": 1661327447,
            "status": "canceled",
            "test_clock": None,
            "transfer_data": None,
            "trial_end": None,
            "trial_start": None,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_update_fail(mocker):
    mocker.patch("stripe.Subscription.modify", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_delete_success(mocker):
    mocker.patch(
        "stripe.Subscription.delete",
        return_value={
            "id": customer_company_subscription_id,
            "object": "subscription",
            "application": None,
            "application_fee_percent": None,
            "automatic_tax": {"enabled": True},
            "billing_cycle_anchor": 1662442520,
            "billing_thresholds": None,
            "cancel_at": None,
            "cancel_at_period_end": False,
            "canceled_at": 1663028320,
            "collection_method": "charge_automatically",
            "created": 1662442520,
            "currency": "jpy",
            "current_period_end": 1665034520,
            "current_period_start": 1662442520,
            "customer": "cus_MJ6hEExPZcvXnV",
            "days_until_due": None,
            "default_payment_method": customer_company_payment_method_id,
            "default_source": None,
            "default_tax_rates": [],
            "description": None,
            "discount": None,
            "ended_at": None,
            "items": {
                "object": "list",
                "data": [
                    {
                        "id": "si_MNfnRT3T9DRdKI",
                        "object": "subscription_item",
                        "billing_thresholds": None,
                        "created": 1662442521,
                        "metadata": {},
                        "price": {
                            "id": "price_1Ld5nNFfyrzQ8SuG7ySEWUCW",
                            "object": "price",
                            "active": True,
                            "billing_scheme": "per_unit",
                            "created": 1662009509,
                            "currency": "jpy",
                            "custom_unit_amount": None,
                            "livemode": False,
                            "lookup_key": None,
                            "metadata": {},
                            "nickname": None,
                            "product": "prod_MLnOoN0d1NZFjC",
                            "recurring": {
                                "aggregate_usage": None,
                                "interval": "month",
                                "interval_count": 1,
                                "usage_type": "licensed",
                            },
                            "tax_behavior": "exclusive",
                            "tiers_mode": None,
                            "transform_quantity": None,
                            "type": "recurring",
                            "unit_amount": 12000,
                            "unit_amount_decimal": "12000",
                        },
                        "quantity": 1,
                        "subscription": customer_company_subscription_id,
                        "tax_rates": [],
                    }
                ],
                "has_more": False,
                "url": f"/v1/subscription_items?subscription={customer_company_subscription_id}",  # noqa
            },
            "latest_invoice": "in_1LeuRQFfyrzQ8SuGO5FpfHw5",
            "livemode": False,
            "metadata": {},
            "next_pending_invoice_item_invoice": None,
            "pause_collection": None,
            "payment_settings": {
                "payment_method_options": None,
                "payment_method_types": None,
                "save_default_payment_method": "off",
            },
            "pending_invoice_item_interval": None,
            "pending_setup_intent": None,
            "pending_update": None,
            "schedule": None,
            "start_date": 1662442520,
            "status": "canceled",
            "test_clock": None,
            "transfer_data": None,
            "trial_end": None,
            "trial_start": None,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_delete_fail(mocker):
    mocker.patch(
        "stripe.Subscription.delete", side_effect=Exception,
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_schedule_show_success(mocker):
    mocker.patch(
        "stripe.SubscriptionSchedule.retrieve",
        return_value={
            "id": "sub_sched_1Lab8BFfyrzQ8SuGZdiuuuJb",
            "object": "subscription_schedule",
            "application": None,
            "canceled_at": 1661489192,
            "completed_at": None,
            "created": 1661414979,
            "current_phase": {
                "start_date": customer_company_subscribed_at,
                "end_date": customer_company_renewed_at,
            },
            "customer": customer_company_customer_id,
            "default_settings": {
                "application_fee_percent": None,
                "automatic_tax": {"enabled": False},
                "billing_cycle_anchor": "automatic",
                "billing_thresholds": None,
                "collection_method": "charge_automatically",
                "default_payment_method": None,
                "description": None,
                "invoice_settings": {"days_until_due": None},
                "transfer_data": None,
            },
            "end_behavior": "release",
            "livemode": False,
            "metadata": {"company_id": "69dc5637-0191-3220-effa-4f3ed9d7e68e"},
            "phases": [
                {
                    "add_invoice_items": [],
                    "application_fee_percent": None,
                    "billing_cycle_anchor": None,
                    "billing_thresholds": None,
                    "collection_method": None,
                    "coupon": None,
                    "currency": "jpy",
                    "default_payment_method": None,
                    "default_tax_rates": [],
                    "description": None,
                    "end_date": 1661488089,
                    "invoice_settings": None,
                    "items": [
                        {
                            "billing_thresholds": None,
                            "price": "price_1LWtQpFfyrzQ8SuGeU1VN2Zf",
                            "quantity": 1,
                            "tax_rates": [],
                        }
                    ],
                    "metadata": {},
                    "proration_behavior": "create_prorations",
                    "start_date": 1661414977,
                    "transfer_data": None,
                    "trial_end": None,
                },
                {
                    "add_invoice_items": [],
                    "application_fee_percent": None,
                    "automatic_tax": {"enabled": False},
                    "billing_cycle_anchor": None,
                    "billing_thresholds": None,
                    "collection_method": None,
                    "coupon": None,
                    "currency": "jpy",
                    "default_payment_method": None,
                    "default_tax_rates": [],
                    "description": None,
                    "end_date": 1692950977,
                    "invoice_settings": None,
                    "items": [
                        {
                            "billing_thresholds": None,
                            "price": "price_1Laq35FfyrzQ8SuGhS9oNiA1",
                            "quantity": 1,
                            "tax_rates": [],
                        }
                    ],
                    "metadata": {},
                    "proration_behavior": "create_prorations",
                    "start_date": 1661488089,
                    "transfer_data": None,
                    "trial_end": None,
                },
            ],
            "released_at": None,
            "released_subscription": None,
            "status": "canceled",
            "subscription": customer_company_subscription_id,
            "test_clock": None,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_schedule_show_fail(mocker):
    mocker.patch("stripe.SubscriptionSchedule.retrieve", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_schedule_create_success_without_coupon(mocker):
    mocker.patch(
        "stripe.SubscriptionSchedule.create",
        return_value={
            "id": "sub_sched_1Lab8BFfyrzQ8SuGZdiuuuJb",
            "object": "subscription_schedule",
            "application": None,
            "canceled_at": 1661489192,
            "completed_at": None,
            "created": 1661925797,
            "current_phase": {
                "start_date": customer_company_subscribed_at,
                "end_date": customer_company_renewed_at,
            },
            "customer": customer_company_customer_id,
            "default_settings": {
                "application_fee_percent": None,
                "automatic_tax": {"enabled": False},
                "billing_cycle_anchor": "automatic",
                "billing_thresholds": None,
                "collection_method": "charge_automatically",
                "default_payment_method": None,
                "description": None,
                "invoice_settings": {"days_until_due": None},
                "transfer_data": None,
            },
            "end_behavior": "release",
            "livemode": False,
            "metadata": {"company_id": "69dc5637-0191-3220-effa-4f3ed9d7e68e"},
            "phases": [
                {
                    "add_invoice_items": [],
                    "application_fee_percent": None,
                    "billing_cycle_anchor": None,
                    "billing_thresholds": None,
                    "collection_method": None,
                    "coupon": None,
                    "currency": "jpy",
                    "default_payment_method": None,
                    "default_tax_rates": [],
                    "description": None,
                    "end_date": customer_company_renewed_at,
                    "invoice_settings": None,
                    "items": [
                        {
                            "billing_thresholds": None,
                            "price": "price_1LWtQpFfyrzQ8SuGeU1VN2Zf",
                            "quantity": 1,
                            "tax_rates": [],
                        }
                    ],
                    "metadata": {},
                    "proration_behavior": "create_prorations",
                    "start_date": customer_company_subscribed_at,
                    "transfer_data": None,
                    "trial_end": None,
                }
            ],
            "released_at": None,
            "released_subscription": None,
            "status": "canceled",
            "subscription": customer_company_subscription_id,
            "test_clock": None,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_schedule_create_success_with_coupon(mocker):
    mocker.patch(
        "stripe.SubscriptionSchedule.create",
        return_value={
            "id": "sub_sched_1LeawHFfyrzQ8SuG9wb7pym8",
            "object": "subscription_schedule",
            "application": None,
            "canceled_at": None,
            "completed_at": None,
            "created": 1662367553,
            "current_phase": {
                "end_date": customer_company_renewed_at,
                "start_date": customer_company_subscribed_at,
            },
            "customer": "cus_MNHsM45xfNaSCr",
            "default_settings": {
                "application_fee_percent": None,
                "automatic_tax": {"enabled": False},
                "billing_cycle_anchor": "automatic",
                "billing_thresholds": None,
                "collection_method": "charge_automatically",
                "default_payment_method": None,
                "default_source": None,
                "description": "和光純薬株式会社",
                "invoice_settings": None,
                "transfer_data": None,
            },
            "end_behavior": "release",
            "livemode": False,
            "metadata": {"company_id": "0a5fc9fe-9d3d-4eab-94f1-f1a373e2597b"},
            "phases": [
                {
                    "add_invoice_items": [],
                    "application_fee_percent": None,
                    "billing_cycle_anchor": None,
                    "billing_thresholds": None,
                    "collection_method": None,
                    "coupon": "YHIwe5T6",
                    "currency": "jpy",
                    "default_payment_method": None,
                    "default_tax_rates": [],
                    "description": None,
                    "end_date": 1662453952,
                    "invoice_settings": None,
                    "items": [
                        {
                            "billing_thresholds": None,
                            "plan": "price_1LbwXcFfyrzQ8SuGjspcnKsq",
                            "price": "price_1LbwXcFfyrzQ8SuGjspcnKsq",
                            "quantity": 1,
                            "tax_rates": [],
                        }
                    ],
                    "metadata": {},
                    "proration_behavior": "create_prorations",
                    "start_date": 1662367552,
                    "transfer_data": None,
                    "trial_end": None,
                }
            ],
            "released_at": None,
            "released_subscription": None,
            "renewal_interval": None,
            "status": "active",
            "subscription": customer_company_subscription_id,
            "test_clock": None,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_schedule_create_fail(mocker):
    mocker.patch("stripe.SubscriptionSchedule.create", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_schedule_update_success(mocker):
    mocker.patch(
        "stripe.SubscriptionSchedule.modify",
        return_value={
            "id": "sub_sched_1Lab8BFfyrzQ8SuGZdiuuuJb",
            "object": "subscription_schedule",
            "application": None,
            "canceled_at": 1661489192,
            "completed_at": None,
            "created": 1661414979,
            "current_phase": {
                "start_date": customer_company_subscribed_at,
                "end_date": customer_company_renewed_at,
            },
            "customer": customer_company_customer_id,
            "default_settings": {
                "application_fee_percent": None,
                "automatic_tax": {"enabled": False},
                "billing_cycle_anchor": "automatic",
                "billing_thresholds": None,
                "collection_method": "charge_automatically",
                "default_payment_method": None,
                "description": None,
                "invoice_settings": {"days_until_due": None},
                "transfer_data": None,
            },
            "end_behavior": "release",
            "livemode": False,
            "metadata": {"company_id": "69dc5637-0191-3220-effa-4f3ed9d7e68e"},
            "phases": [
                {
                    "add_invoice_items": [],
                    "application_fee_percent": None,
                    "billing_cycle_anchor": None,
                    "billing_thresholds": None,
                    "collection_method": None,
                    "coupon": None,
                    "currency": "jpy",
                    "default_payment_method": None,
                    "default_tax_rates": [],
                    "description": None,
                    "end_date": customer_company_renewed_at,
                    "invoice_settings": None,
                    "items": [
                        {
                            "billing_thresholds": None,
                            "price": "price_1LWtQpFfyrzQ8SuGeU1VN2Zf",
                            "quantity": 1,
                            "tax_rates": [],
                        }
                    ],
                    "metadata": {},
                    "proration_behavior": "create_prorations",
                    "start_date": customer_company_subscribed_at,
                    "transfer_data": None,
                    "trial_end": None,
                },
                {
                    "add_invoice_items": [],
                    "application_fee_percent": None,
                    "automatic_tax": {"enabled": False},
                    "billing_cycle_anchor": None,
                    "billing_thresholds": None,
                    "collection_method": None,
                    "coupon": None,
                    "currency": "jpy",
                    "default_payment_method": None,
                    "default_tax_rates": [],
                    "description": None,
                    "end_date": 1692950977,
                    "invoice_settings": None,
                    "items": [
                        {
                            "billing_thresholds": None,
                            "price": "price_1Laq35FfyrzQ8SuGhS9oNiA1",
                            "quantity": 1,
                            "tax_rates": [],
                        }
                    ],
                    "metadata": {},
                    "proration_behavior": "create_prorations",
                    "start_date": 1661488089,
                    "transfer_data": None,
                    "trial_end": None,
                },
            ],
            "released_at": None,
            "released_subscription": None,
            "status": "canceled",
            "subscription": customer_company_subscription_id,
            "test_clock": None,
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_stripe_subscription_schedule_update_fail(mocker):
    mocker.patch("stripe.SubscriptionSchedule.modify", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_webhook_payment_intent_succeed(mocker):
    mocker.patch(
        "stripe.Webhook.construct_event",
        return_value={
            "id": "evt_1Lf3esFfyrzQ8SuGYCWj23ZE",
            "object": "event",
            "api_version": "2020-08-27",
            "created": 1662477950,
            "data": {
                "object": {
                    "id": "in_1Lf27RFfyrzQ8SuGmrbjXT2l",
                    "object": "invoice",
                    "account_country": "JP",
                    "account_name": "Good Moneyger",
                    "account_tax_ids": None,
                    "amount_due": 50000,
                    "amount_paid": 50000,
                    "amount_remaining": 0,
                    "application": None,
                    "application_fee_amount": None,
                    "attempt_count": 1,
                    "attempted": True,
                    "auto_advance": False,
                    "automatic_tax": {"enabled": False, "status": None},
                    "billing_reason": "subscription_create",
                    "charge": "ch_3Lf3eqFfyrzQ8SuG1FsWacji",
                    "collection_method": "charge_automatically",
                    "created": 1662472033,
                    "currency": "jpy",
                    "custom_fields": None,
                    "customer": customer_company_customer_id,
                    "customer_address": None,
                    "customer_email": "f-oda+nissan@good-mgr.com",
                    "customer_name": "株式会社日産",
                    "customer_phone": None,
                    "customer_shipping": None,
                    "customer_tax_exempt": "none",
                    "customer_tax_ids": [],
                    "default_payment_method": None,
                    "default_source": None,
                    "default_tax_rates": [],
                    "description": None,
                    "discount": None,
                    "discounts": [],
                    "due_date": None,
                    "ending_balance": 0,
                    "footer": None,
                    "hosted_invoice_url": "https://invoice.stripe.com/i/acct_1LNpH1FfyrzQ8SuG/test_YWNjdF8xTE5wSDFGZnlyelE4U3VHLF9NTm5pQ1NxYmZCampvVWYydXVCdnByQlBoaVRadFpsLDUzMDE4NzUw0200oJd8bEOA?s=ap",  # noqa
                    "invoice_pdf": "https://pay.stripe.com/invoice/acct_1LNpH1FfyrzQ8SuG/test_YWNjdF8xTE5wSDFGZnlyelE4U3VHLF9NTm5pQ1NxYmZCampvVWYydXVCdnByQlBoaVRadFpsLDUzMDE4NzUw0200oJd8bEOA/pdf?s=ap",  # noqa
                    "last_finalization_error": None,
                    "lines": {
                        "object": "list",
                        "data": [
                            {
                                "id": "il_1Lf27RFfyrzQ8SuGlLIMCVX8",
                                "object": "line_item",
                                "amount": 50000,
                                "amount_excluding_tax": 50000,
                                "currency": "jpy",
                                "description": """
                                    1 × SDS_500枚プラン (at ¥50,000 / month)
                                """,
                                "discount_amounts": [],
                                "discountable": True,
                                "discounts": [],
                                "livemode": False,
                                "metadata": {},
                                "period": {"end": 1665064032, "start": 1662472032,},
                                "plan": {
                                    "id": "price_1LewyAFfyrzQ8SuGayCt3YR6",
                                    "object": "plan",
                                    "active": True,
                                    "aggregate_usage": None,
                                    "amount": 50000,
                                    "amount_decimal": "50000",
                                    "billing_scheme": "per_unit",
                                    "created": 1662452238,
                                    "currency": "jpy",
                                    "interval": "month",
                                    "interval_count": 1,
                                    "livemode": False,
                                    "metadata": {},
                                    "nickname": None,
                                    "product": "prod_MNiOaL7AlGiXUf",
                                    "tiers_mode": None,
                                    "transform_usage": None,
                                    "trial_period_days": None,
                                    "usage_type": "licensed",
                                },
                                "price": {
                                    "id": "price_1LewyAFfyrzQ8SuGayCt3YR6",
                                    "object": "price",
                                    "active": True,
                                    "billing_scheme": "per_unit",
                                    "created": 1662452238,
                                    "currency": "jpy",
                                    "custom_unit_amount": None,
                                    "livemode": False,
                                    "lookup_key": None,
                                    "metadata": {},
                                    "nickname": None,
                                    "product": "prod_MNiOaL7AlGiXUf",
                                    "recurring": {
                                        "aggregate_usage": None,
                                        "interval": "month",
                                        "interval_count": 1,
                                        "trial_period_days": None,
                                        "usage_type": "licensed",
                                    },
                                    "tax_behavior": "exclusive",
                                    "tiers_mode": None,
                                    "transform_quantity": None,
                                    "type": "recurring",
                                    "unit_amount": 50000,
                                    "unit_amount_decimal": "50000",
                                },
                                "proration": False,
                                "proration_details": {"credited_items": None},
                                "quantity": 1,
                                "subscription": "sub_1Lf27QFfyrzQ8SuGUGaz1D7Y",
                                "subscription_item": "si_MNniqKqJ2X6yZY",
                                "tax_amounts": [],
                                "tax_rates": [],
                                "type": "subscription",
                                "unit_amount_excluding_tax": "50000",
                            }
                        ],
                        "has_more": False,
                        "total_count": 1,
                        "url": """
                            /v1/invoices/in_1Lf27RFfyrzQ8SuGmrbjXT2l/lines
                        """,
                    },
                    "livemode": False,
                    "metadata": {},
                    "next_payment_attempt": None,
                    "number": "E34E6D2B-0002",
                    "on_behalf_of": None,
                    "paid": True,
                    "paid_out_of_band": False,
                    "payment_intent": "pi_3Lf3eqFfyrzQ8SuG1Cr5Kvdm",
                    "payment_settings": {
                        "default_mandate": None,
                        "payment_method_options": None,
                        "payment_method_types": None,
                    },
                    "period_end": 1662472032,
                    "period_start": 1662472032,
                    "post_payment_credit_notes_amount": 0,
                    "pre_payment_credit_notes_amount": 0,
                    "quote": None,
                    "receipt_number": None,
                    "rendering_options": None,
                    "starting_balance": 0,
                    "statement_descriptor": None,
                    "status": "paid",
                    "status_transitions": {
                        "finalized_at": 1662477947,
                        "marked_uncollectible_at": None,
                        "paid_at": 1662477947,
                        "voided_at": None,
                    },
                    "subscription": customer_company_subscription_id,
                    "subtotal": 50000,
                    "subtotal_excluding_tax": 50000,
                    "tax": None,
                    "test_clock": None,
                    "total": 50000,
                    "total_discount_amounts": [],
                    "total_excluding_tax": 50000,
                    "total_tax_amounts": [],
                    "transfer_data": None,
                    "webhooks_delivered_at": 1662472033,
                }
            },
            "livemode": False,
            "pending_webhooks": 2,
            "request": {"id": None, "idempotency_key": None},
            "type": "invoice.payment_succeeded",
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_webhook_customer_subscription_updated_special_plan(mocker):
    mocker.patch(
        "stripe.Webhook.construct_event",
        return_value={
            "id": "evt_1LhnllFfyrzQ8SuGnOl6MbIV",
            "object": "event",
            "api_version": "2020-08-27",
            "created": 1663131857,
            "data": {
                "object": {
                    "id": "sub_1LhnlCFfyrzQ8SuGd2Ifq9zB",
                    "object": "subscription",
                    "application": None,
                    "application_fee_percent": None,
                    "automatic_tax": {"enabled": False},
                    "billing_cycle_anchor": 1663131822,
                    "billing_thresholds": None,
                    "cancel_at": None,
                    "cancel_at_period_end": False,
                    "canceled_at": None,
                    "collection_method": "charge_automatically",
                    "created": 1663131822,
                    "currency": "jpy",
                    "current_period_end": 1663218222,
                    "current_period_start": 1663131822,
                    "customer": customer_company_customer_id,
                    "days_until_due": None,
                    "default_payment_method": None,
                    "default_source": None,
                    "default_tax_rates": [],
                    "description": "株式会社みずほ銀行",
                    "discount": None,
                    "ended_at": None,
                    "items": {
                        "object": "list",
                        "data": [
                            {
                                "id": "si_MQf5aLR53a0qzZ",
                                "object": "subscription_item",
                                "billing_thresholds": None,
                                "created": 1663131857,
                                "metadata": {},
                                "plan": {
                                    "id": settings.STRIPE_PRICE_ENTERPRISE,
                                    "object": "plan",
                                    "active": True,
                                    "aggregate_usage": None,
                                    "amount": 100000,
                                    "amount_decimal": "100000",
                                    "billing_scheme": "per_unit",
                                    "created": 1661735608,
                                    "currency": "jpy",
                                    "interval": "day",
                                    "interval_count": 1,
                                    "livemode": False,
                                    "metadata": {},
                                    "nickname": None,
                                    "product": "prod_MKblHmJPXIj8xo",
                                    "tiers_mode": None,
                                    "transform_usage": None,
                                    "trial_period_days": None,
                                    "usage_type": "licensed",
                                },
                                "price": {
                                    "id": settings.STRIPE_PRICE_ENTERPRISE,
                                    "object": "price",
                                    "active": True,
                                    "billing_scheme": "per_unit",
                                    "created": 1661735608,
                                    "currency": "jpy",
                                    "custom_unit_amount": None,
                                    "livemode": False,
                                    "lookup_key": None,
                                    "metadata": {},
                                    "nickname": None,
                                    "product": "prod_MKblHmJPXIj8xo",
                                    "recurring": {
                                        "aggregate_usage": None,
                                        "interval": "day",
                                        "interval_count": 1,
                                        "trial_period_days": None,
                                        "usage_type": "licensed",
                                    },
                                    "tax_behavior": "inclusive",
                                    "tiers_mode": None,
                                    "transform_quantity": None,
                                    "type": "recurring",
                                    "unit_amount": 100000,
                                    "unit_amount_decimal": "100000",
                                },
                                "quantity": 1,
                                "subscription": customer_company_subscription_id,
                                "tax_rates": [],
                            }
                        ],
                        "has_more": False,
                        "total_count": 1,
                        "url": f"/v1/subscription_items?subscription={customer_company_subscription_id}",  # noqa
                    },
                    "latest_invoice": "in_1LhnlCFfyrzQ8SuGOaIqgUwe",
                    "livemode": False,
                    "metadata": {},
                    "next_pending_invoice_item_invoice": None,
                    "pause_collection": None,
                    "payment_settings": {
                        "payment_method_options": None,
                        "payment_method_types": None,
                        "save_default_payment_method": None,
                    },
                    "pending_invoice_item_interval": None,
                    "pending_setup_intent": None,
                    "pending_update": None,
                    "plan": {
                        "id": settings.STRIPE_PRICE_ENTERPRISE,
                        "object": "plan",
                        "active": True,
                        "aggregate_usage": None,
                        "amount": 100000,
                        "amount_decimal": "100000",
                        "billing_scheme": "per_unit",
                        "created": 1661735608,
                        "currency": "jpy",
                        "interval": "day",
                        "interval_count": 1,
                        "livemode": False,
                        "metadata": {},
                        "nickname": None,
                        "product": "prod_MKblHmJPXIj8xo",
                        "tiers_mode": None,
                        "transform_usage": None,
                        "trial_period_days": None,
                        "usage_type": "licensed",
                    },
                    "quantity": 1,
                    "schedule": customer_company_subscription_schedule_id,
                    "start_date": 1663131821,
                    "status": "active",
                    "test_clock": None,
                    "transfer_data": None,
                    "trial_end": None,
                    "trial_start": None,
                },
                "previous_attributes": {
                    "items": {
                        "data": [
                            {
                                "id": "si_MQf5iEqlyaoC2e",
                                "object": "subscription_item",
                                "billing_thresholds": None,
                                "created": 1663131822,
                                "metadata": {},
                                "plan": {
                                    "id": settings.STRIPE_PRICE_FREE,
                                    "object": "plan",
                                    "active": True,
                                    "aggregate_usage": None,
                                    "amount": 10000,
                                    "amount_decimal": "10000",
                                    "billing_scheme": "per_unit",
                                    "created": 1661736293,
                                    "currency": "jpy",
                                    "interval": "day",
                                    "interval_count": 1,
                                    "livemode": False,
                                    "metadata": {},
                                    "nickname": None,
                                    "product": "prod_MKbwEtyQTohjLr",
                                    "tiers_mode": None,
                                    "transform_usage": None,
                                    "trial_period_days": None,
                                    "usage_type": "licensed",
                                },
                                "price": {
                                    "id": settings.STRIPE_PRICE_FREE,
                                    "object": "price",
                                    "active": True,
                                    "billing_scheme": "per_unit",
                                    "created": 1661736293,
                                    "currency": "jpy",
                                    "custom_unit_amount": None,
                                    "livemode": False,
                                    "lookup_key": None,
                                    "metadata": {},
                                    "nickname": None,
                                    "product": "prod_MKbwEtyQTohjLr",
                                    "recurring": {
                                        "aggregate_usage": None,
                                        "interval": "day",
                                        "interval_count": 1,
                                        "trial_period_days": None,
                                        "usage_type": "licensed",
                                    },
                                    "tax_behavior": "inclusive",
                                    "tiers_mode": None,
                                    "transform_quantity": None,
                                    "type": "recurring",
                                    "unit_amount": 10000,
                                    "unit_amount_decimal": "10000",
                                },
                                "quantity": 1,
                                "subscription": customer_company_subscription_id,
                                "tax_rates": [],
                            }
                        ]
                    },
                    "plan": {
                        "id": settings.STRIPE_PRICE_FREE,
                        "amount": 10000,
                        "amount_decimal": "10000",
                        "created": 1661736293,
                        "product": "prod_MKbwEtyQTohjLr",
                    },
                },
            },
            "livemode": False,
            "pending_webhooks": 2,
            "request": {
                "id": "req_bEJwi2qwpq76dy",
                "idempotency_key": "4e80070f-2c1b-4f44-aa8f-6592a9682fe3",
            },
            "type": "customer.subscription.updated",
        },
    )
    yield


@pytest.fixture(scope="function")
def mock_google_storage_upload_success(mocker):
    mocker.patch("app.crud.crud_storage.upload", return_value=None)
    yield


@pytest.fixture(scope="function")
def mock_google_storage_upload_fail(mocker):
    mocker.patch("app.crud.crud_storage.upload", side_effect=Exception)
    yield


@pytest.fixture(scope="function")
def mock_get_scan_data(mocker):
    response = MockResponse(json_data=sds_data, status_code=200)

    mocker.patch("requests.post", return_value=response)
    yield


@pytest.fixture(scope="function")
def mock_get_scan_data_bad_request(mocker):
    response = MockResponse(json_data="Bad Request", status_code=400)

    mocker.patch("requests.post", return_value=response)
    yield


@pytest.fixture(scope="function")
def mock_get_scan_data_fail(mocker):
    mocker.patch("requests.post", side_effect=Exception)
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
def create_dynamic_lists():
    session = SessionLocal()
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
def create_dynamic_lists_with_admin_company():
    session = SessionLocal()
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
def create_dynamic_list_results():
    session = SessionLocal()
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