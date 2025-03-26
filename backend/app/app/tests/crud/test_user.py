import pytest
from app import crud
from app.constant.enum import RoleId
from app.core.security import verify_password
from app.schemas.user import UserCreate, UserUpdatePassword
from app.tests.constant.seed import (customer_company_second_user_uuid,
                                     customer_company_user_department,
                                     customer_company_user_first_name,
                                     customer_company_user_last_name,
                                     customer_company_user_middle_name,
                                     customer_company_user_phone,
                                     customer_company_user_position)
from app.tests.utils.utils import random_email, random_lower_string
from sqlalchemy.orm import Session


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
        role_id=RoleId.USER_VIEWER,
        is_active=True,
        phone=customer_company_user_phone,
        position=customer_company_user_position,
        locale="ja-JP",
    )
    user = crud.user.create(db, obj_in=user_in)
    db.commit()
    assert user.email == email
    assert hasattr(user, "hashed_password")
    assert user.first_name == customer_company_user_first_name
    assert user.last_name == customer_company_user_last_name
    assert user.middle_name == customer_company_user_middle_name
    assert user.position == customer_company_user_position
    assert user.phone == customer_company_user_phone
    assert user.locale == "ja-JP"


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
        role_id=RoleId.USER_VIEWER,
        is_active=True,
        phone=customer_company_user_phone,
        position=customer_company_user_position,
    )
    user = crud.user.create(db, obj_in=user_in)
    db.commit()
    authenticated_user = crud.user.authenticate(
        db, email=email, password=password,)
    db.commit()
    assert authenticated_user
    assert user.email == authenticated_user.email
    assert user.first_name == authenticated_user.first_name
    assert user.last_name == authenticated_user.last_name
    assert user.middle_name == authenticated_user.middle_name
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
    user_in_update = UserUpdatePassword(password=new_password)

    crud.user.update_password(db, db_obj=prev_user, obj_in=user_in_update)
    db.commit()
    next_user = crud.user.get(db, uuid=prev_user.uuid)
    assert next_user
    assert next_user.email == prev_user.email
    assert verify_password(new_password, next_user.hashed_password)


def test_update_user_locale(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_superuser,
    teardown,
) -> None:
    new_locale = "en-US"  # Using a different locale from the default "ja-JP"
    prev_user = crud.user.get_by_email(db, email=create_user.email)
    assert prev_user is not None
    
    # Create a minimal update dict with just the locale field
    user_in_update = {"locale": new_locale}

    # Use the generic update method to update the locale
    crud.user.update(db, db_obj=prev_user, obj_in=user_in_update)
    db.commit()
    
    next_user = crud.user.get(db, uuid=prev_user.uuid)
    assert next_user is not None
    assert next_user.email == prev_user.email
    assert next_user.locale == new_locale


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
