from typing import Generator

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from pydantic import ValidationError
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.constant.enum import RoleId
from app.core import security
from app.core.config import settings
from app.db.session import SessionLocal

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_SERVER_PATH_PREFIX}/login/access-token"
)


def get_db() -> Generator:
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()


def get_current_user(
    db: Session = Depends(get_db), token: str = Depends(reusable_oauth2)
) -> models.User:
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        token_data = schemas.TokenPayload(**payload)
    except (jwt.JWTError, ValidationError):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="ログインの有効期限が切れました。再度ログインをしてください",
        )
    user = crud.user.get_by_uuid(db, uuid=token_data.sub)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


def get_current_active_user(
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if not crud.user.is_active(current_user):
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


def get_current_active_superuser(
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if not crud.user.is_superuser(current_user):
        raise HTTPException(
            status_code=400, detail="The user doesn't have enough privileges"
        )
    return current_user


def is_assistant_and_more(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if current_user.role_id < RoleId.ASSISTANT:
        raise HTTPException(status_code=403, detail="Not Authorized Role")
    return current_user


def is_supervisor_and_more(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if current_user.role_id < RoleId.SUPERVISOR:
        raise HTTPException(status_code=403, detail="Not Authorized Role")
    return current_user


def is_manager_and_more(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if current_user.role_id < RoleId.MANAGER:
        raise HTTPException(status_code=403, detail="Not Authorized Role")
    return current_user


def is_admin(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if current_user.role_id < RoleId.ADMIN:
        raise HTTPException(status_code=403, detail="Not Authorized Role")
    return current_user


def is_company_user(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    company_id: str = "",
) -> models.Company:
    company = crud.company.get_by_uuid(db=db, uuid=current_user.company_id,)

    if company.uuid != company_id:
        raise HTTPException(status_code=403, detail="Not Company User")
    return company


def is_auth(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    user_id: str = "",
) -> models.User:
    user = crud.user.get_by_uuid(db=db, uuid=user_id,)
    if user is None:
        raise HTTPException(status_code=403, detail="Not User")

    if user.uuid != current_user.uuid:
        raise HTTPException(status_code=403, detail="Not User")
    return user
