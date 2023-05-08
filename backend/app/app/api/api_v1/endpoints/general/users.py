import traceback
import uuid
from typing import Any, List

from fastapi import APIRouter, Body, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.constant.enum import RoleId
from app.core.config import settings
from app.utils import send_new_account_email

router = APIRouter()


@router.get("/", response_model=List[schemas.User])
def read_users(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(deps.get_current_active_superuser),
) -> Any:
    """
    Retrieve users.
    """
    try:
        users = crud.user.get_multi(db, skip=skip, limit=limit)
        return users

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/", response_model=schemas.User)
def create_user(
    *,
    db: Session = Depends(deps.get_db),
    first_name: str = Body(...),
    last_name: str = Body(...),
    middle_name: str = Body(...),
    password: str = Body(...),
    email: EmailStr = Body(...),
    company_id: str = Body(None),
    department: str = Body(...),
    position: str = Body(...),
    phone: str = Body(...),
    current_user: models.User = Depends(deps.get_current_active_superuser),
) -> Any:
    """
    Create new user.
    """
    try:
        user_in = schemas.UserCreate(
            uuid=str(uuid.uuid4()),
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            email=email,
            password=password,
            company_id=company_id,
            role_id=RoleId.DEFAULT,
            phone=phone,
            position=position,
            department=department,
        )
        user = crud.user.get_by_email(db, email=user_in.email)
        if user:
            return JSONResponse(
                status_code=400,
                content="The user with this username already exists in the system.",
            )
        user = crud.user.create(db, obj_in=user_in)
        if settings.EMAILS_ENABLED and user_in.email:
            send_new_account_email(
                email_to=user_in.email,
                username=user_in.email,
                password=user_in.password,
            )

        db.commit()

        return user

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put("/me", response_model=schemas.User)
def update_user_me(
    *,
    db: Session = Depends(deps.get_db),
    password: str = Body(None),
    first_name: str = Body(None),
    last_name: str = Body(None),
    middle_name: str = Body(None),
    email: EmailStr = Body(None),
    department: str = Body(""),
    position: str = Body(""),
    phone: str = Body(""),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update own user.
    """
    try:
        current_user_data = jsonable_encoder(current_user)
        user_in = schemas.UserUpdate(**current_user_data)
        if password is not None:
            user_in.password = password
        if first_name is not None:
            user_in.first_name = first_name
        if last_name is not None:
            user_in.last_name = last_name
        if middle_name is not None:
            user_in.middle_name = middle_name
        if email is not None:
            user_in.email = email
        if department is not None:
            user_in.department = department
        if position is not None:
            user_in.position = position
        if phone is not None:
            user_in.phone = phone
        user = crud.user.update(db, db_obj=current_user, obj_in=user_in)

        db.commit()

        return user

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/me", response_model=schemas.User)
def read_user_me(
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get current user.
    """
    try:
        return current_user

    except Exception as e:
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/open", response_model=schemas.User)
def create_user_open(
    *,
    db: Session = Depends(deps.get_db),
    password: str = Body(...),
    email: EmailStr = Body(...),
    first_name: str = Body(None),
    last_name: str = Body(None),
    middle_name: str = Body(None),
) -> Any:
    """
    Create new user without the need to be logged in.
    """
    try:
        if not settings.USERS_OPEN_REGISTRATION:
            return JSONResponse(
                status_code=403,
                content="Open user registration is forbidden on this server",
            )
        user = crud.user.get_by_email(db, email=email)
        if user:
            return JSONResponse(
                status_code=400,
                content="The user with this username already exists in the system",
            )
        user_id = str(uuid.uuid4())
        user_in = schemas.UserCreate(
            uuid=user_id,
            password=password,
            email=email,
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
        )
        user = crud.user.create(db, obj_in=user_in)

        db.commit()

        return user

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/{user_id}", response_model=schemas.User)
def read_user_by_id(
    user_id: str,
    current_user: models.User = Depends(deps.get_current_active_user),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Get a specific user by id.
    """
    try:
        user = crud.user.get(db, uuid=user_id)
        if user == current_user:
            return user
        if not crud.user.is_superuser(current_user):
            return JSONResponse(
                status_code=400, content="The user doesn't have enough privileges"
            )

        db.commit()

        return user

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put("/{user_id}", response_model=schemas.User)
def update_user(
    *,
    db: Session = Depends(deps.get_db),
    user_id: str,
    user_in: schemas.UserUpdate,
    current_user: models.User = Depends(deps.get_current_active_superuser),
) -> Any:
    """
    Update a user.
    """
    try:
        user = crud.user.get(db, uuid=user_id)
        if not user:
            return JSONResponse(
                status_code=404,
                content="The user with this username does not exist in the system",
            )
        user = crud.user.update(db, db_obj=user, obj_in=user_in)

        db.commit()

        return user

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(status_code=400, content="Bad Request",)

