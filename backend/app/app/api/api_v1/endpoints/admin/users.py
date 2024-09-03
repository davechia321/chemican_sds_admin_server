import uuid
import re
from typing import Any, List, Optional

from fastapi import APIRouter, Body, Depends, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.constant.enum import RoleId
from app.constant.regex import PASSWORD_PATTERN
from app.models import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas import DepartmentUserCreate

router = APIRouter()
cloud_logger = CloudLogger()


class AdminGetUsers(BaseModel):
    total: int
    users: List[schemas.user.UserResponse]


@router.get("/admin", response_model=AdminGetUsers)
def get_admin_users(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = Query(default=50, ge=1),
    page: Optional[int] = Query(default=0, ge=0),
    keyword: Optional[str] = Query(default=""),
    companyId: Optional[str] = Query(default=""),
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
    skip = page * limit
    try:
        keyword_escaped = re.escape(keyword.lower())
        users = crud.admin_user.get_users_by_email_name_company(db=db, keyword=keyword_escaped, company_id=companyId, limit=limit, skip=skip)
        total = crud.admin_user.count(db=db, keyword=keyword_escaped, company_id=companyId)

        res = jsonable_encoder({
            "total": total,
            "users": users,
        })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.post("/admin", response_model=schemas.user.UserResponse)
def create_admin_user(
    *,
    db: Session = Depends(deps.get_db),
    first_name: str = Body(""),
    last_name: str = Body(""),
    middle_name: str = Body(""),
    email: EmailStr = Body(""),
    phone: str = Body(""),
    departments: List[str] = Body([]),
    position: str = Body(""),
    company_id: str = Body(""),
    role_id: int = Body(RoleId.USER_VIEWER),
    password: str = Body(default="11AAaa!!", regex=PASSWORD_PATTERN),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        first_name(str): 招待したユーザーの氏名
        last_name(str): 招待したユーザーの氏名
        middle_name(str): 招待したユーザーの氏名
        email(str): 招待したユーザーのemail
        password(str): 招待したユーザーのpassword
    Returns:
        None
    """
    try:
        user = crud.admin_user.get_by_email(db, email=email)
        if user is not None:
            return JSONResponse(
                status_code=400,
                content="The user with this username already exists in the system.",
            )
        user_id = str(uuid.uuid4())
        user_in = schemas.admin_user.AdminUserCreate(
            uuid=user_id,
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            email=email,
            company_id=company_id,
            password=password,
            is_active=True,
            role_id=role_id,
            position=position,
            phone=phone,
        )
        user = crud.admin_user.create(db, obj_in=user_in)

        db.refresh(user)
        db.commit()

        return JSONResponse(content=jsonable_encoder(user))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.put(
    "/{user_id}/admin",
    response_model=schemas.admin_user.AdminUserResponse,
)
def update_admin_user(
    *,
    db: Session = Depends(deps.get_db),
    user_id: str = "",
    first_name: str = Body(...),
    last_name: str = Body(...),
    middle_name: str = Body(...),
    email: EmailStr = Body(...),
    departments: List[str] = Body([]),
    position: str = Body(...),
    phone: str = Body(...),
    company_id: str = Body(...),
    role_id: int = Body(...),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        first_name(str): 招待したユーザーの氏名
        last_name(str): 招待したユーザーの氏名
        middle_name(str): 招待したユーザーの氏名
        email(str): 招待したユーザーのemail
        password(str): 招待したユーザーのpassword
    Returns:
        None
    """
    try:
        user = crud.admin_user.get_by_uuid(db, uuid=user_id)
        if user is None:
            return JSONResponse(
                status_code=400,
                content="The user with this username already exists in the system.",
            )
        user_in = schemas.admin_user.AdminUserUpdate(
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            email=email,
            position=position,
            phone=phone,
            company_id=company_id,
            role_id=role_id,
            is_active=user.is_active,
            deleted_at=user.deleted_at,
        )
        user = crud.admin_user.update(db, db_obj=user, obj_in=user_in)

        db.refresh(user)
        db.commit()

        return JSONResponse(content=jsonable_encoder(user))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.delete(
    "/{user_id}/admin",
    response_model=schemas.admin_user.AdminUserResponse,
)
def delete_admin_user(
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
        user = crud.admin_user.get_by_uuid(db, uuid=user_id)
        if user is None:
            return JSONResponse(
                status_code=400,
                content="The user with this username already exists in the system.",
            )

        crud.department_user.delete_all_by_user_id(db, user_id=user_id)
        crud.admin_user.delete(db, email=user.email)

        db.refresh(user)
        db.commit()

        return JSONResponse(content=jsonable_encoder(user))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.get("", response_model=AdminGetUsers)
def get_client_users(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = Query(default=50, ge=1),
    page: Optional[int] = Query(default=0, ge=0),
    keyword: Optional[str] = Query(default=""),
    companyId: Optional[str] = Query(default=""),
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
    skip = page * limit
    try:
        keyword_escaped = re.escape(keyword.lower())
        users = crud.user.get_users_by_email_name_company(db=db, keyword=keyword_escaped, company_id=companyId, limit=limit, skip=skip)
        total = crud.user.count(db=db, keyword=keyword_escaped, company_id=companyId)

        res = jsonable_encoder({
            "total": total,
            "users": users,
        })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.post("", response_model=schemas.user.UserResponse)
def create_client_user(
    *,
    db: Session = Depends(deps.get_db),
    first_name: str = Body(""),
    last_name: str = Body(""),
    middle_name: str = Body(""),
    email: EmailStr = Body(""),
    phone: str = Body(""),
    departments: List[str] = Body([]),
    position: str = Body(""),
    company_id: str = Body(""),
    role_id: int = Body(RoleId.USER_VIEWER),
    password: str = Body(default="11AAaa!!", regex=PASSWORD_PATTERN),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        first_name(str): 招待したユーザーの氏名
        last_name(str): 招待したユーザーの氏名
        middle_name(str): 招待したユーザーの氏名
        email(str): 招待したユーザーのemail
        password(str): 招待したユーザーのpassword
    Returns:
        None
    """
    try:
        user = crud.user.get_by_email(db, email=email)
        if user is not None:
            return JSONResponse(
                status_code=400,
                content="The user with this username already exists in the system.",
            )
        user_id = str(uuid.uuid4())
        user_in = schemas.user.UserCreate(
            uuid=user_id,
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            email=email,
            company_id=company_id,
            password=password,
            is_active=True,
            role_id=role_id,
            position=position,
            phone=phone,
        )
        user = crud.user.create(db, obj_in=user_in)

        company_departments = crud.department.get_by_company_id(db, company_id=company_id)
        company_department_id_set = {d.uuid for d in company_departments}
        for d_in in departments:
            if d_in not in company_department_id_set:
                return JSONResponse(
                    status_code=400,
                    content="Bad Request",
                )

        department_user_in_list = [DepartmentUserCreate(
            department_id=d,
            user_id=user_id
        ) for d in departments]
        if department_user_in_list:
            crud.department_user.create_bulk(db, list_obj_in=department_user_in_list)

        db.refresh(user)
        db.commit()

        return JSONResponse(content=jsonable_encoder(user))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.put("/me", response_model=schemas.user.UserResponse)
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
    is_tfa: bool = Body(None),
    is_authenticator: bool = Body(None),
    is_sms: bool = Body(None),
    is_email: bool = Body(None),
    tfa_secret: str = Body(None),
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
        if is_tfa is not None:
            user_in.is_tfa = is_tfa
        if is_authenticator is not None:
            user_in.is_authenticator = is_authenticator
        if is_sms is not None:
            user_in.is_sms = is_sms
        if is_email is not None:
            user_in.is_email = is_email
        if tfa_secret is not None:
            user_in.tfa_secret = tfa_secret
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


@router.get("/me", response_model=schemas.admin_user.AdminUserResponse)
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


@router.put("/{user_id}", response_model=schemas.user.UserResponse)
def admin_update_user(
    *,
    db: Session = Depends(deps.get_db),
    user_id: str = "",
    first_name: str = Body(...),
    last_name: str = Body(...),
    middle_name: str = Body(...),
    email: EmailStr = Body(...),
    departments: List[str] = Body([]),
    position: str = Body(...),
    phone: str = Body(...),
    company_id: str = Body(...),
    role_id: int = Body(...),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    """
    Args:
        company_id(str): companyテーブルのuuid。
        first_name(str): 招待したユーザーの氏名
        last_name(str): 招待したユーザーの氏名
        middle_name(str): 招待したユーザーの氏名
        email(str): 招待したユーザーのemail
        password(str): 招待したユーザーのpassword
    Returns:
        None
    """
    try:
        user = crud.user.get_by_uuid(db, uuid=user_id)
        if user is None:
            return JSONResponse(
                status_code=400,
                content="The user with this username already exists in the system.",
            )
        user_in = schemas.user.UserUpdate(
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            email=email,
            position=position,
            phone=phone,
            company_id=company_id,
            role_id=role_id,
            is_active=user.is_active,
            is_tfa=user.is_tfa,
            is_authenticator=user.is_authenticator,
            is_sms=user.is_sms,
            is_email=user.is_email,
            tfa_secret=user.tfa_secret,
            deleted_at=user.deleted_at,
        )
        user = crud.user.update(db, db_obj=user, obj_in=user_in)

        # 所属部署の delete-insert
        crud.department_user.delete_all_by_user_id(db, user_id=user_id)
        department_user_in_list = [DepartmentUserCreate(
            department_id=d,
            user_id=user_id
        ) for d in departments]
        if department_user_in_list:
            crud.department_user.create_bulk(db, list_obj_in=department_user_in_list)

        db.refresh(user)
        db.commit()

        return JSONResponse(content=jsonable_encoder(user))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.delete("/{user_id}", response_model=schemas.user.UserResponse)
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
            return JSONResponse(
                status_code=400,
                content="The user with this username already exists in the system.",
            )

        crud.user.delete(db, email=user.email)

        db.refresh(user)
        db.commit()

        return JSONResponse(content=jsonable_encoder(user))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
