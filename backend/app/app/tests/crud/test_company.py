from datetime import datetime

from sqlalchemy.orm import Session

from app import crud
from app.constant.enum import PlanId
from app.models.company import Company
from app.schemas.company import CompanyCreate, CompanyUpdate


def test_create_company(
    db: Session, teardown_before_test, create_superuser, teardown
) -> None:
    company_in = CompanyCreate(
        name="株式会社Good Moneyger",
        uuid="86b3152a-49a8-f07a-3984-3b9213030f4f",
        customer_id="cus_xxxxxxxxx",
        plan_id=PlanId.FREE,
        next_paid_at=None,
        subscription_id="",
    )
    company = crud.company.create(db, obj_in=company_in)
    db.commit()
    assert company.uuid == company_in.uuid
    assert company.customer_id == company_in.customer_id
    assert company.subscription_id == company_in.subscription_id
    assert company.name == company_in.name
    assert company.deleted_at is None


def test_update_company(
    db: Session, teardown_before_test, create_company, create_superuser, teardown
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
        phone=create_company.phone,
        customer_id=create_company.customer_id,
        plan_id=PlanId.FREE,
        next_paid_at=None,
        subscription_id="",
    )
    crud.company.update(db, db_obj=prev_company, obj_in=company_in)
    db.commit()

    next_company = db.query(Company).filter(Company.uuid == create_company.uuid).first()
    if next_company is None:
        raise Exception

    assert next_company.name == company_in.name
    assert next_company.uuid == company_in.uuid
    assert next_company.phone == company_in.phone
    assert next_company.customer_id == company_in.customer_id
    assert next_company.plan_id == company_in.plan_id
    assert next_company.next_paid_at == company_in.next_paid_at
    assert next_company.subscription_id == company_in.subscription_id
    assert next_company.deleted_at is None


def test_get_by_uuid_success(
    db: Session, teardown_before_test, create_company, teardown
) -> None:
    company = crud.company.get_by_uuid(db, uuid=create_company.uuid)

    assert company is not None
    assert company.uuid == create_company.uuid
    assert company.customer_id == create_company.customer_id
    assert company.subscription_id == create_company.subscription_id
    assert company.name == create_company.name
    assert company.phone == create_company.phone
    assert company.next_paid_at == create_company.next_paid_at
    assert company.subscribed_at == create_company.subscribed_at
    assert company.renewed_at == create_company.renewed_at
    assert company.deleted_at is None


def test_get_by_uuid_fail_when_company_deleted(
    db: Session, teardown_before_test, create_deleted_company, teardown
) -> None:
    company = crud.company.get_by_uuid(db, uuid=create_deleted_company.uuid)

    assert company is None


def test_get_by_customer_id_success(
    db: Session, teardown_before_test, create_company, teardown
) -> None:
    company = crud.company.get_by_customer_id(
        db, customer_id=create_company.customer_id
    )

    assert company is not None
    assert company.uuid == create_company.uuid
    assert company.name == create_company.name
    assert company.phone == create_company.phone
    assert company.customer_id == create_company.customer_id
    assert company.subscription_id == create_company.subscription_id
    assert company.next_paid_at == create_company.next_paid_at
    assert company.subscribed_at == create_company.subscribed_at
    assert company.renewed_at == create_company.renewed_at
    assert company.deleted_at is None


def test_get_by_customer_id_fail_when_company_deleted(
    db: Session, teardown_before_test, create_deleted_company, teardown
) -> None:
    company = crud.company.get_by_customer_id(
        db, customer_id=create_deleted_company.customer_id
    )

    assert company is None


def test_get_company_users_success(
    db: Session, teardown_before_test, create_company, create_user, teardown
) -> None:
    users = crud.company.get_company_users(db, company_id=create_company.uuid)

    for user in users:
        assert user.email == create_user.email
        assert user.first_name == create_user.first_name
        assert user.last_name == create_user.last_name
        assert user.middle_name == create_user.middle_name
        assert user.company_id == create_user.company_id
        assert user.deleted_at is None
        assert user.department == create_user.department
        assert user.position == create_user.position
        assert user.phone == create_user.phone


def test_get_companies(
    db: Session, teardown_before_test, create_companies, teardown
) -> None:
    companies = crud.company.get_all(db, skip=0, limit=100)
    db.commit()

    assert len(companies) == 10


def test_get_companies_with_limit(
    db: Session, teardown_before_test, create_companies, teardown
) -> None:
    companies = crud.company.get_all(db, skip=0, limit=5)
    db.commit()

    assert len(companies) == 5


def test_delete_company(
    db: Session, teardown_before_test, create_companies, teardown
) -> None:
    crud.company.delete(db, uuid=create_companies[0].uuid, deleted_at=datetime.now())
    db.commit()
    
    companies = crud.company.get_all(db, skip=0, limit=100)
    db.commit()

    assert len(companies) == 9


def test_delete_company_fail(
    db: Session, teardown_before_test, create_companies, teardown
) -> None:
    try:
        crud.company.delete(db, uuid="invalid_uuid", deleted_at=datetime.now())
        db.commit()
    except Exception as e:
        assert e is not None
    
    companies = crud.company.get_all(db, skip=0, limit=100)
    db.commit()

    assert len(companies) == 10


def test_count_company(
    db: Session, teardown_before_test, create_companies, teardown
) -> None:    
    total = crud.company.count(db)
    db.commit()

    assert total == 10


def test_count_company_without_delete_company(
    db: Session, teardown_before_test, create_companies, teardown
) -> None:    
    crud.company.delete(db, uuid=create_companies[0].uuid, deleted_at=datetime.now())
    db.commit()

    total = crud.company.count(db)
    db.commit()

    assert total == 9
