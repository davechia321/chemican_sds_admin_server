import traceback
from datetime import timedelta
from typing import Any

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.enum import RoleId
from app.core import security
from app.core.config import settings
from app.plugin.cloud_logger import CloudLogger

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
        elif not crud.user.is_active(user):
            return JSONResponse(status_code=400, content="Inactive user")
        elif user.role_id < RoleId.ASSISTANT:
            return JSONResponse(status_code=403, content="Unauthorized")
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

        db.commit()

        return {
            "access_token": security.create_access_token(
                user.uuid, expires_delta=access_token_expires
            ),
            "token_type": "bearer",
        }

    except Exception as e:
        db.rollback()
        print(e)
        print(traceback.format_exc())
        return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)
