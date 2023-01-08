import uuid
from datetime import datetime
from typing import Any, Optional, List

from fastapi import APIRouter, Body, Depends, Form, HTTPException, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

from app import crud
from app.models import User
from app.schemas import UserCreate, UserUpdate
from app.api import deps
from app.constant.enum import RoleId
from app.core.config import settings
from app.plugin.aws import send_email
from app.utils import generate_password_reset_token

router = APIRouter()


class AdminGetUsersCompany(BaseModel):
    uuid: str
    name: str


class AdminGetUsersUser(BaseModel):
    uuid: str
    name: str
    email: str
    company_id: str
    role_id: int
    company: AdminGetUsersCompany


class AdminGetUsers(BaseModel):
    total: int
    users: List[AdminGetUsersUser]


class AdminCreateUser(BaseModel):
    name: str
    email: str
    company_id: str


class AdminUpdateUser(BaseModel):
    name: str
    email: str
    company_id: str
    role_id: int


class AdminDeleteUser(BaseModel):
    name: str
    email: str
    company_id: str
    deleted_at: datetime


@router.get("", response_model=AdminGetUsers)
def admin_get_users(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = Query(None),
    page: Optional[int] = Query(None),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    """
    Args:
        company_id(str): company_idで絞り込みたいときはクエリに追加
        limit(int): ページネーション1ページあたりの数
        page(int): ページネーションのページ
    Returns:
        None
    """
    try:
        if limit is None:
            limit = 50
        if page is None:
            page = 0

        users = crud.user.get_all(db=db, limit=limit, skip=limit * page)
        total = crud.user.count(db=db)

        res = jsonable_encoder(
            AdminGetUsers(
                total=total,
                users=[
                    AdminGetUsersUser(
                        uuid=user.uuid,
                        name=user.name,
                        email=user.email,
                        company_id=user.company_id,
                        role_id=user.role_id,
                        company=AdminGetUsersCompany(
                            uuid=user.company.uuid, name=user.company.name,
                        ),
                    )
                    for user in users
                ],
            )
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.post("", response_model=AdminCreateUser)
def admin_create_user(
    *,
    db: Session = Depends(deps.get_db),
    name: str = Body(""),
    email: EmailStr = Body(""),
    company_id: str = Body(""),
    role_id: int = Body(RoleId.DEFAULT),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        name(str): 招待したユーザーの氏名
        email(str): 招待したユーザーのemail
        password(str): 招待したユーザーのpassword
    Returns:
        None
    """
    try:
        user = crud.user.get_by_email(db, email=email)
        if user is not None:
            print(user)
            raise HTTPException(
                status_code=400,
                detail="The user with this username already exists in the system.",
            )
        user_id = str(uuid.uuid4())
        user_in = UserCreate(
            uuid=user_id,
            name=name,
            email=email,
            company_id=company_id,
            password=str(uuid.uuid4()),
            is_active=True,
            role_id=role_id,
        )
        user = crud.user.create(db, obj_in=user_in)

        password_reset_token = generate_password_reset_token(email=email)
        send_email(
            toList=[email],
            subject=f"[ケミカンSDS-OCR]{current_user.name}様からケミカンSDS-OCRに招待されています",  # noqa
            content=f"""
お世話になります。
ケミカンSDS-OCRです。

下記URLからパスワードを変更をお願いいたします。
パスワード変更画面はこちらです。
{settings.API_SERVER_HOST}/#/reset-password?token={password_reset_token}

===================================
株式会社Good Moneyger（グッドマネージャー）
〒104-0045
東京都中央区築地 3-7-1
===================================
            """,
        )

        res = jsonable_encoder(
            AdminCreateUser(name=name, email=email, company_id=company_id,)
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.put("/{user_id}", response_model=AdminCreateUser)
def admin_update_user(
    *,
    db: Session = Depends(deps.get_db),
    user_id: str = "",
    name: str = Body(...),
    email: EmailStr = Body(...),
    company_id: str = Body(...),
    role_id: int = Body(...),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        name(str): 招待したユーザーの氏名
        email(str): 招待したユーザーのemail
        password(str): 招待したユーザーのpassword
    Returns:
        None
    """
    try:
        user = crud.user.get_by_uuid(db, uuid=user_id)
        if user is None:
            print(user)
            raise HTTPException(
                status_code=400,
                detail="The user with this username already exists in the system.",
            )
        user_in = UserUpdate(
            uuid=user.uuid,
            name=name,
            email=email,
            company_id=company_id,
            role_id=role_id,
        )
        user = crud.user.update(db, db_obj=user, obj_in=user_in)

        res = jsonable_encoder(
            AdminUpdateUser(
                name=name, email=email, company_id=company_id, role_id=role_id
            )
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.delete("/{user_id}", response_model=AdminDeleteUser)
def admin_delete_user(
    *,
    db: Session = Depends(deps.get_db),
    user_id: str = "",
    current_user: User = Depends(deps.is_admin),
) -> Any:
    """
    Args:
        user_id(str): 削除するユーザーのuuid
    Returns:
        None
    """
    try:
        user = crud.user.get_by_uuid(db, uuid=user_id)
        if user is None:
            raise HTTPException(
                status_code=400,
                detail="The user with this username already exists in the system.",
            )

        crud.user.delete(db, email=user.email)

        res = jsonable_encoder(
            AdminDeleteUser(
                name=user.name,
                email=user.email,
                company_id=user.company_id,
                deleted_at=user.deleted_at,
            )
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )

