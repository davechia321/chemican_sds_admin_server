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
from app.plugin.cloud_logger import CloudLogger

router = APIRouter()
cloud_logger = CloudLogger()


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
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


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
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
