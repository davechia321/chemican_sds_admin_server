import base64
import traceback
import uuid
from datetime import datetime
from typing import Any, List, Optional

from dateutil.relativedelta import relativedelta
from fastapi import APIRouter, Body, Depends, Query, status
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.enum import PlanId, RoleId
from app.constant.regex import PASSWORD_PATTERN
from app.core.config import settings
from app.crud.crud_stripe import stripe_customer_create
from app.models.user import User
from app.plugin.dateparser import parse_datetime_string
from app.plugin.slack import sendSlackNotification
from app.schemas.company import CompanyCreate, CompanyUpdate
from app.schemas.user import UserCreate
from app.plugin.cloud_logger import CloudLogger

router = APIRouter()
cloud_logger = CloudLogger()


class AdminCreateCompanyCompanyUser(BaseModel):
    uuid: str
    first_name: str
    last_name: str
    middle_name: str
    email: str
    company_id: str
    role_id: int
    department: str
    position: str
    phone: str


class AdminCreateCompanyCompany(BaseModel):
    uuid: str
    name: str
    phone: str
    customer_id: str
    subscription_id: str
    plan_id: int
    next_paid_at: Optional[datetime]
    renewed_at: Optional[datetime]
    subscribed_at: Optional[datetime]
    users: List[AdminCreateCompanyCompanyUser]


class AdminCreateCompany(BaseModel):
    company: AdminCreateCompanyCompany


@router.get("", response_model=List[schemas.Company])
def get_companies(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = Query(None),
    page: Optional[int] = Query(None),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        if limit is None:
            limit = 50
        if page is None:
            page = 0

        companies = crud.company.get_all(
            db=db,
            skip=page * limit,
            limit=limit,
        )

        # ASSISTANTは企業名が見えないようにする
        if current_user.role_id == RoleId.ASSISTANT:
            for i in range(len(companies)):
                companies[i].name = ""

        return JSONResponse(content=jsonable_encoder(companies))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="Bad Request",
        )


@router.get("/count", response_model=List[schemas.Company])
def count_companies(
    *,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        result = crud.company.count(db=db)

        return JSONResponse(content=jsonable_encoder({
            "total": result,
        }))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="Bad Request",
        )


@router.get("/{company_id}/sdses/{uuid}/pdf", response_model=schemas.Company)
def get_admin_company_sds_pdf(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    uuid: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        # 指定したファイルがDBになければエラー
        sds = crud.sds.get_sds(
            db,
            uuid=uuid,
        )
        if sds is None:
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content="Bad Request",
            )

        filepath = f"sds/{company_id}/{sds.timestamp}.{sds.name}"
        filename = f"{sds.timestamp}.{sds.name}"

        # Cloud Storageから署名付きURLを取得
        content = crud.crud_storage.get_file(filepath=filepath, filename=filename)

        res = jsonable_encoder(
            {
                "data": base64.b64encode(content),
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="Bad Request",
        )


@router.post("", response_model=AdminCreateCompany)
def create_company(
    *,
    db: Session = Depends(deps.get_db),
    name: str = Body(...),
    plan_id: int = Body(...),
    subscribed_at: str = Body(default=None),
    renewed_at: str = Body(default=None),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        company_id = str(uuid.uuid4())

        obj_in = CompanyCreate(
            uuid=company_id,
            name=name,
            phone="",
            customer_id="",
            next_paid_at=None,
            subscribed_at=parse_datetime_string(subscribed_at),
            renewed_at=parse_datetime_string(renewed_at),
            plan_id=plan_id,
            subscription_id="",
        )
        crud.company.create(
            db,
            obj_in=obj_in,
        )

        db.commit()

        return JSONResponse(content={})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)


@router.post("/users", response_model=AdminCreateCompany)
def create_company_with_user(
    *,
    db: Session = Depends(deps.get_db),
    first_name: str = Body(...),
    last_name: str = Body(...),
    middle_name: str = Body(...),
    password: str = Body(default="11AAaa!!", regex=PASSWORD_PATTERN),
    company_name: str = Body(...),
    email: EmailStr = Body(...),
    plan_id: int = Body(...),
    department: str = Body(...),
    position: str = Body(...),
    phone: str = Body(...),
    subscribed_at: str = Body(default=None),
    renewed_at: str = Body(default=None),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        user = crud.user.get_by_email(db, email=email)
        if user:
            return JSONResponse(
                content={"data": "このメールアドレスは登録済みです。メールアドレスに間違いがないかご確認ください。"},
                status_code=400,
            )

        company_id = str(uuid.uuid4())
        user_id = str(uuid.uuid4())
        customer = stripe_customer_create(
            company_id=company_id,
            company_name=company_name,
            email=email,
        )

        obj_in_company = CompanyCreate(
            uuid=company_id,
            name=company_name,
            phone="",
            customer_id=customer["id"],
            next_paid_at=None,
            subscribed_at=parse_datetime_string(subscribed_at),
            renewed_at=parse_datetime_string(renewed_at),
            plan_id=plan_id,
            subscription_id="",
        )
        obj_in_user = UserCreate(
            uuid=user_id,
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            email=email,
            company_id=company_id,
            password=password,
            is_active=True,
            role_id=RoleId.DEFAULT,
            department=department,
            position=position,
            phone=phone,
        )
        crud.company.create_with_user(
            db,
            obj_in_company=obj_in_company,
            obj_in_user=obj_in_user,
        )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"新規ユーザーが登録されました\n企業名: {company_name}\n氏名: {first_name + last_name}\nEmail: {email}\n部署名: {department}\n役職: {position}\n電話番号: {phone}",  # noqa
        )

        db.commit()

        res = jsonable_encoder(
            AdminCreateCompany(
                company=AdminCreateCompanyCompany(
                    uuid=company_id,
                    name=company_name,
                    phone="",
                    customer_id=customer["id"],
                    plan_id=plan_id,
                    next_paid_at=None,
                    renewed_at=parse_datetime_string(renewed_at),
                    subscribed_at=parse_datetime_string(subscribed_at),
                    subscription_id="",
                    users=[
                        AdminCreateCompanyCompanyUser(
                            uuid=user_id,
                            first_name=first_name,
                            last_name=last_name,
                            middle_name=middle_name,
                            email=email,
                            company_id=company_id,
                            role_id=RoleId.DEFAULT,
                            department=department,
                            position=position,
                            phone=phone,
                        )
                    ],
                )
            )
        )

        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)


@router.put("/{company_id}", response_model=AdminCreateCompany)
def update_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    name: str = Body(...),
    plan_id: int = Body(...),
    subscribed_at: str = Body(default=None),
    renewed_at: str = Body(default=None),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        prev_company = crud.company.get(
            db,
            uuid=company_id,
        )
        if prev_company is None:
            return JSONResponse(
                content={"data": "企業が存在しません"},
                status_code=400,
            )

        obj_in = CompanyUpdate(
            uuid=company_id,
            name=name,
            phone="",
            customer_id="",
            next_paid_at=None,
            subscribed_at=parse_datetime_string(subscribed_at),
            renewed_at=parse_datetime_string(renewed_at),
            plan_id=plan_id,
            subscription_id="",
        )

        crud.company.update(
            db,
            db_obj=prev_company,
            obj_in=obj_in,
        )

        db.commit()

        return JSONResponse(content={})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)


@router.delete("/{company_id}", response_model=AdminCreateCompany)
def delete_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        prev_company = crud.company.get(
            db,
            uuid=company_id,
        )
        if prev_company is None:
            return JSONResponse(
                content={"data": "企業が存在しません"},
                status_code=400,
            )

        deleted_at = datetime.now()

        crud.company.delete(
            db,
            uuid=company_id,
            deleted_at=deleted_at,
        )

        crud.user.delete_company_users(
            db,
            company_id=company_id,
            deleted_at=deleted_at,
        )

        crud.sds.delete_company_sdses(
            db,
            company_id=company_id,
            deleted_at=deleted_at,
        )

        db.commit()

        return JSONResponse(content={})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)
