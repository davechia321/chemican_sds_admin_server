import traceback
from datetime import timedelta
from typing import Any

from app import crud, schemas
from app.api import deps
from app.constant.enum import RoleId
from app.core import security
from app.core.config import settings
from app.core.security import generate_jwt_token
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from fastapi import APIRouter, Body, Depends
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordRequestForm
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


@router.post("/login/access-token", response_model=schemas.Token)
def login(
    db: Session = Depends(deps.get_db),
    form_data: OAuth2PasswordRequestForm = Depends(),
) -> Any:
    """
    OAuth2 compatible token login, get an access token for future requests
    """
    try:
        user = crud.user.authenticate(
            db, email=form_data.username, password=form_data.password
        )

        if not user:
            return JSONResponse(status_code=400, content="Incorrect email or password")
        elif not user.is_active:
            return JSONResponse(status_code=400, content="Inactive user")
        elif user.role_id < RoleId.ASSISTANT:
            return JSONResponse(status_code=403, content="Unauthorized")

        db.commit()
        access_token = generate_jwt_token(
            uuid=user.uuid,
            delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)
