import time

from sqlalchemy.orm import Session

from app import crud
from app.enum.enum import PlanId
from app.models.company import Company
from app.schemas.company import CompanyCreate, CompanyUpdate


def test_create_company(db: Session, create_superuser, teardown) -> None:
    company_in = CompanyCreate(
        name="株式会社Good Moneyger",
        uuid="86b3152a-49a8-f07a-3984-3b9213030f4f",
        customer_id="cus_xxxxxxxxx",
        plan_id=PlanId.FREE,
        next_paid_at=None,
        subscription_id="",
    )
    company = crud.company.create(db, obj_in=company_in)
    assert company.name == company_in.name
    assert company.uuid == company_in.uuid
    assert company.customer_id == company_in.customer_id
    assert company.subscription_id == company_in.subscription_id


def test_update_company(
    db: Session, create_company, create_superuser, teardown
) -> None:
    prev_company = Company(
        uuid=create_company.uuid,
        name=create_company.name,
        customer_id=create_company.customer_id,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
    )
    company_in = CompanyUpdate(
        name="株式会社AFTER",
        uuid=create_company.uuid,
        customer_id=create_company.customer_id,
        plan_id=PlanId.FREE,
        next_paid_at=None,
        subscription_id="",
    )
    crud.company.update(db, db_obj=prev_company, obj_in=company_in)

    next_company = db.query(Company).filter(Company.uuid == create_company.uuid).first()

    assert next_company.name == company_in.name
    assert next_company.uuid == company_in.uuid
    assert next_company.customer_id == company_in.customer_id
    assert next_company.plan_id == company_in.plan_id
    assert next_company.next_paid_at == company_in.next_paid_at
    assert next_company.subscription_id == company_in.subscription_id
