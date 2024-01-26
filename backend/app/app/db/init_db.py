import uuid

from sqlalchemy.orm import Session

from app import crud, schemas
from app.constant.enum import PlanId, RoleId
from app.core.config import settings
from app.db import base  # noqa: F401

# make sure all SQL Alchemy models are imported (app.db.base) before initializing DB
# otherwise, SQL Alchemy might fail to initialize relationships properly
# for more details: https://github.com/tiangolo/full-stack-fastapi-postgresql/issues/28


def init_db(db: Session) -> None:
    # Tables should be created with Alembic migrations
    # But if you don't want to use migrations, create
    # the tables un-commenting the next line
    # Base.metadata.create_all(bind=engine)

    company = crud.company.get_by_uuid(db, uuid=settings.FIRST_SUPERUSER_COMPANY_UUID)
    if not company:
        company_in = schemas.CompanyCreate(
            name="株式会社GoodMoneyger",
            subscribed_at=None,
            customer_id="",
            subscription_id="",
            uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
            next_paid_at=None,
            renewed_at=None,
            plan_id=PlanId.FREE,
            phone="",
            deleted_at=None,
        )
        company = crud.company.create(db, obj_in=company_in)  # noqa: F841
    user = crud.user.get_by_email(db, email=settings.FIRST_SUPERUSER)
    if not user:
        user_in = schemas.UserCreate(
            first_name="ケミカン",
            middle_name="",
            last_name="スーパーユーザー",
            uuid=str(uuid.uuid4()),
            email=settings.FIRST_SUPERUSER,
            password=settings.FIRST_SUPERUSER_PASSWORD,
            company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
            role_id=RoleId.ADMIN,
            department="開発",
            position="エンジニア",
            phone="03-1234-5678",
            is_active=True,
            deleted_at=None,
        )
        user = crud.user.create(db, obj_in=user_in)  # noqa: F841
