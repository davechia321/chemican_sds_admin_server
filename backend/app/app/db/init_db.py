import sys
import uuid

from sqlalchemy.orm import Session

from app import crud, schemas
from app.constant.enum import PlanId, RoleId
from app.core.config import settings
from app.db.session import SessionLocal


def init_db(
    db: Session,
    email: str,
    password: str,
) -> None:
    company = crud.company.get_by_uuid(
        db,
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
    )
    company_id = str(uuid.uuid4())
    if company is None:
        company_in = schemas.CompanyCreate(
            name="株式会社GoodMoneyger",
            subscribed_at=None,
            customer_id="",
            subscription_id="",
            uuid=company_id,
            next_paid_at=None,
            renewed_at=None,
            plan_id=PlanId.ENTERPRISE,
            phone="03-1111-1111",
            deleted_at=None,
        )
        company = crud.company.create(db, obj_in=company_in)  # noqa: F841
    user = crud.user.get_by_email(db, email=settings.FIRST_SUPERUSER)
    if user is None:
        user_in = schemas.UserCreate(
            first_name="ケミカン",
            middle_name="",
            last_name="スーパーユーザー",
            uuid=str(uuid.uuid4()),
            email=email,
            password=password,
            company_id=company_id,
            role_id=RoleId.ADMIN,
            department="開発",
            position="エンジニア",
            phone="03-1234-5678",
            is_active=True,
            deleted_at=None,
        )
        user = crud.user.create(db, obj_in=user_in)  # noqa: F841
    db.commit()
    db.close()


if __name__ == "__main__":
    args = sys.argv
    init_db(db=SessionLocal(), email=args[1], password=args[2])
