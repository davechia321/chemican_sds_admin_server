import time
from sqlalchemy.orm import Session

from app import crud
from app.schemas.company import CompanyCreate, CompanyUpdate
from app.enum.enum import PlanId


def test_create_company(db: Session, create_superuser, teardown) -> None:
    company_in = CompanyCreate(
        name="株式会社Good Moneyger",
        uuid="86b3152a-49a8-f07a-3984-3b9213030f4f",
        customer_id="cus_xxxxxxxxx",
        plan_id=PlanId.FREE,
        next_paid_at=None,
    )
    company = crud.company.create(db, obj_in=company_in)
    assert company.name == company_in.name
    assert company.uuid == company_in.uuid
    assert company.customer_id == company_in.customer_id

def test_update_company(db: Session, create_superuser, teardown) -> None:
    company_in = CompanyCreate(
        name="株式会社BREFORE",
        company_id="5b0aa24d-67fe-f185-4756-de2daaafc53b",
        customer_id="cus_xxxxxxxxx",
        plan_id=PlanId.FREE,
        next_paid_at=time.time(),
    )
    prev_company = crud.company.create(db, obj_in=company_in)
    company_in = CompanyUpdate(
        name="株式会社AFTER",
        uuid="5b0aa24d-67fe-f185-4756-de2daaafc53b",
        customer_id="cus_xxxxxxxxx",
        plan_id=PlanId.FREE,
        next_paid_at=None,
    )
    next_company = crud.company.update(db, db_obj=prev_company, obj_in=company_in)
    assert next_company.name == company_in.name
    assert next_company.uuid == company_in.uuid
    assert next_company.customer_id == company_in.customer_id
    assert next_company.plan_id == company_in.plan_id
