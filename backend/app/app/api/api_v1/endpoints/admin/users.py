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


@router.get("", response_model=AdminGetUsers)
def admin_get_users(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = Query(None),
    page: Optional[int] = Query(None),
    keyword: str = Query(None),
    companyId: str = Query(None),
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

        if keyword is None:
            keyword = ""
        if companyId is None:
            companyId = ""
        keyword = re.escape(keyword.lower())
        print("--------------------------------------aa"+keyword)
        users = crud.user.get_users_by_email_name_company(db=db,keyword=keyword,company_id=companyId)
        #total = crud.user.count(db=db)
        total = crud.user.selected_count(db=db,keyword=keyword,company_id=companyId)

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
def admin_create_user(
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
            # TODO: 正規化完了後に削除
            department="",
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


@router.get("/me", response_model=schemas.user.UserResponse)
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
            # TODO: 正規化完了後に削除
            department="",
            position=position,
            phone=phone,
            company_id=company_id,
            role_id=role_id,
            is_active=user.is_active,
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
