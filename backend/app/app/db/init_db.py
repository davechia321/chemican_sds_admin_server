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
            customer_id="",
            subscription_id="",
            uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
            next_paid_at=None,
            renewed_at=None,
            plan_id=PlanId.FREE,
        )
        company = crud.company.create(db, obj_in=company_in)  # noqa: F841
    user = crud.user.get_by_email(db, email=settings.FIRST_SUPERUSER)
    if not user:
        user_in = schemas.UserCreate(
            name="",
            uuid="0a5fc9fe-9d3d-4eab-94f1-f1a373e2597b",
            email=settings.FIRST_SUPERUSER,
            password=settings.FIRST_SUPERUSER_PASSWORD,
            company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
            role_id=RoleId.ADMIN,
        )
        user = crud.user.create(db, obj_in=user_in)  # noqa: F841
