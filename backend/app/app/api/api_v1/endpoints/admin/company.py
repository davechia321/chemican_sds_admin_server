import base64
import traceback
import uuid
from datetime import datetime
from typing import Any, List, Optional

from dateutil.relativedelta import relativedelta
from fastapi import APIRouter, Body, Depends, status
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.enum import PlanId, RoleId
from app.core.config import settings
from app.crud.crud_stripe import stripe_customer_create
from app.models.user import User
from app.plugin.slack import sendSlackNotification
from app.schemas.company import CompanyCreate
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
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        companies = crud.company.get_multi(
            db=db,
            skip=0,
            limit=1000,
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
def create_company_with_user(
    *,
    db: Session = Depends(deps.get_db),
    first_name: str = Body(...),
    last_name: str = Body(...),
    middle_name: str = Body(...),
    password: str = Body(...),
    company_name: str = Body(...),
    email: EmailStr = Body(...),
    plan_id: int = Body(...),
    department: str = Body(...),
    position: str = Body(...),
    phone: str = Body(...),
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

        subscribed_at = None
        renewed_at = None
        if plan_id >= PlanId.STARTER.value:
            subscribed_at = datetime.now()
            renewed_at = datetime.now() + relativedelta(years=1)

        obj_in_company = CompanyCreate(
            uuid=company_id,
            name=company_name,
            phone="",
            customer_id=customer["id"],
            next_paid_at=None,
            subscribed_at=subscribed_at,
            renewed_at=renewed_at,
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
                    renewed_at=renewed_at,
                    subscribed_at=subscribed_at,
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
