import pytest
from sqlalchemy.orm import Session

from app import crud
from app.constant.enum import RoleId
from app.core.security import verify_password
from app.schemas.user import UserCreate, UserUpdate
from app.tests.constant.seed import (
    customer_company_second_user_uuid,
    customer_company_user_department,
    customer_company_user_first_name,
    customer_company_user_last_name,
    customer_company_user_middle_name,
    customer_company_user_phone,
    customer_company_user_position,
)
from app.tests.utils.utils import random_email, random_lower_string


def test_create_user(
    db: Session, teardown_before_test, create_company, create_superuser, teardown,
) -> None:
    email = random_email()
    password = random_lower_string()
    user_in = UserCreate(
        uuid=customer_company_second_user_uuid,
        first_name=customer_company_user_first_name,
        last_name=customer_company_user_last_name,
        middle_name=customer_company_user_middle_name,
        company_id=create_company.uuid,
        email=email,
        password=password,
        role_id=RoleId.DEFAULT,
        phone=customer_company_user_phone,
        position=customer_company_user_position,
        department=customer_company_user_department,
    )
    user = crud.user.create(db, obj_in=user_in)
    db.commit()
    assert user.email == email
    assert hasattr(user, "hashed_password")
    assert user.first_name == customer_company_user_first_name
    assert user.last_name == customer_company_user_last_name
    assert user.middle_name == customer_company_user_middle_name
    assert user.department == customer_company_user_department
    assert user.position == customer_company_user_position
    assert user.phone == customer_company_user_phone


def test_authenticate_user(
    db: Session, teardown_before_test, create_company, create_superuser, teardown
) -> None:
    email = random_email()
    password = random_lower_string()
    user_in = UserCreate(
        uuid=customer_company_second_user_uuid,
        first_name=customer_company_user_first_name,
        last_name=customer_company_user_last_name,
        middle_name=customer_company_user_middle_name,
        company_id=create_company.uuid,
        email=email,
        password=password,
        role_id=RoleId.DEFAULT,
        phone=customer_company_user_phone,
        position=customer_company_user_position,
        department=customer_company_user_department,
    )
    user = crud.user.create(db, obj_in=user_in)
    db.commit()
    authenticated_user = crud.user.authenticate(db, email=email, password=password,)
    db.commit()
    assert authenticated_user
    assert user.email == authenticated_user.email
    assert user.first_name == authenticated_user.first_name
    assert user.last_name == authenticated_user.last_name
    assert user.middle_name == authenticated_user.middle_name
    assert user.department == authenticated_user.department
    assert user.position == authenticated_user.position
    assert user.phone == authenticated_user.phone


def test_not_authenticate_user(
    db: Session, teardown_before_test, create_superuser, teardown,
) -> None:
    email = random_email()
    password = random_lower_string()
    user = crud.user.authenticate(db, email=email, password=password)
    db.commit()
    assert user is None


def test_check_if_user_is_active(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_superuser,
    teardown,
) -> None:
    user = crud.user.get_by_email(db, email=create_user.email)
    if user is None:
        pytest.fail(f"Fail When get_by_email (got: {user})")
    is_active = crud.user.is_active(user)
    assert is_active is True


def test_check_if_user_is_superuser(
    db: Session, teardown_before_test, create_superuser, teardown,
) -> None:
    user = crud.user.get_by_email(db, email=create_superuser["user"].email)
    if user is None:
        pytest.fail(f"Fail When get_by_email (got: {user})")
    is_superuser = crud.user.is_superuser(user)
    assert is_superuser is True


def test_check_if_user_is_superuser_normal_user(
    db: Session, teardown_before_test, create_company, create_user, teardown
) -> None:
    is_superuser = crud.user.is_superuser(create_user)
    assert is_superuser is False


def test_get_user(
    db: Session, teardown_before_test, create_company, create_user, teardown
) -> None:
    user = crud.user.get(db, uuid=create_user.uuid)
    assert user
    assert user.email == create_user.email


def test_update_user(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_superuser,
    teardown,
) -> None:
    new_password = random_lower_string()
    prev_user = crud.user.get_by_email(db, email=create_user.email)
    if prev_user is None:
        pytest.fail(f"Fail When gettting prev_user (got: {prev_user})")
    user_in_update = UserUpdate(password=new_password)

    crud.user.update(db, db_obj=prev_user, obj_in=user_in_update)
    db.commit()
    next_user = crud.user.get(db, uuid=prev_user.uuid)
    assert next_user
    assert next_user.email == prev_user.email
    assert verify_password(new_password, next_user.hashed_password)


def test_get_by_email_success(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_superuser,
    teardown,
) -> None:
    user = crud.user.get_by_email(db, email=create_user.email)

    assert user is not None
    assert user.email == create_user.email
    assert user.first_name == create_user.first_name
    assert user.last_name == create_user.last_name
    assert user.middle_name == create_user.middle_name
    assert user.department == create_user.department
    assert user.position == create_user.position
    assert user.phone == create_user.phone
    assert user.company_id == create_user.company_id
    assert user.is_active == create_user.is_active
    assert user.role_id == create_user.role_id
    assert user.deleted_at is None


def test_get_by_email_fail_when_user_is_deleted(
    db: Session,
    teardown_before_test,
    create_company,
    create_deleted_user,
    create_superuser,
    teardown,
) -> None:
    user = crud.user.get_by_email(db, email=create_deleted_user.email)

    assert user is None


def test_delete_user_success(
    db: Session, teardown_before_test, create_company, create_user, teardown,
) -> None:
    response = crud.user.delete(db, email=create_user.email)
    db.commit()

    updated_user = crud.user.get_by_email(db, email=create_user.email)

    assert response.deleted_at is not None
    assert updated_user is None
