import base64
import uuid
from datetime import datetime
from typing import Any, List, Optional

from app import crud, models, schemas
from app.api import deps
from app.constant.enum import PlanId, RoleId
from app.constant.regex import PASSWORD_PATTERN
from app.core.config import settings
from app.crud.crud_stripe import stripe_customer_create
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.plugin.slack import sendSlackNotification
from app.schemas import DepartmentCreate, DepartmentUserCreate
from app.schemas.company import CompanyCreate, CompanyUpdate
from app.schemas.company_plan_schedule import CompanyPlanScheduleCreate
from app.schemas.user import UserCreate
from fastapi import APIRouter, Body, Depends, Query, status
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from google.cloud import storage
from pydantic import BaseModel
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


class AdminCreateCompanyWithUser(BaseModel):
    company: schemas.company.CompanyResponse


class AdminCreateCompany(BaseModel):
    company: schemas.company.CompanyResponse


class CountCompanies(BaseModel):
    total: int


class GetAdminCompanySdsPdf(BaseModel):
    data: str


@router.get("", response_model=List[schemas.company.CompanyResponse])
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

        return JSONResponse(content=jsonable_encoder(companies))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="Bad Request",
        )


# 企業一覧ページで利用する企業情報
@router.get("/summaries", response_model=List[schemas.company.CompanySummaryResponse])
def get_company_summaries(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = Query(None),
    page: Optional[int] = Query(None),
    _: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        if limit is None:
            limit = 50
        if page is None:
            page = 0

        companies = crud.company.get_company_summaries(
            db=db,
            skip=page * limit,
            limit=limit,
        )

        return JSONResponse(content=jsonable_encoder(companies))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="Bad Request",
        )


@router.get("/count", response_model=CountCompanies)
def count_companies(
    *,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        result = crud.company.count(db=db)

        return JSONResponse(
            content=jsonable_encoder(
                {
                    "total": result,
                }
            )
        )

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="Bad Request",
        )


@router.get(
    "/{company_id}/sdses/{uuid}/pdf",
    response_model=GetAdminCompanySdsPdf,
)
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

        filepath = f"sds/{company_id}/{sds.timestamp}.{sds.replaced_name}"

        # Cloud Storageから署名付きURLを取得
        content = crud.crud_storage.get_file(filepath=filepath)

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


@router.post("", response_model=schemas.company.CompanyResponse)
def create_company(
    *,
    db: Session = Depends(deps.get_db),
    name: str = Body(...),
    plan_id: int = Body(...),
    subscribed_at: Optional[datetime] = Body(default=None),
    renewed_at: Optional[datetime] = Body(default=None),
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
            subscribed_at=subscribed_at,
            renewed_at=renewed_at,
            plan_id=plan_id,
            subscription_id="",
        )
        company = crud.company.create(
            db,
            obj_in=obj_in,
        )

        db.commit()

        return JSONResponse(content=jsonable_encoder(company))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)


@router.post("/users", response_model=AdminCreateCompanyWithUser)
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
    subscribed_at: Optional[datetime] = Body(default=None),
    renewed_at: Optional[datetime] = Body(default=None),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        user = crud.user.get_by_email(db, email=email)
        if user:
            return JSONResponse(
                content={
                    "data": "このメールアドレスは登録済みです。メールアドレスに間違いがないかご確認ください。"
                },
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
            role_id=RoleId.USER_ADMIN,
            # TODO: 正規化完了後に削除
            department=department,
            position=position,
            phone=phone,
        )

        company = crud.company.create_with_user(
            db,
            obj_in_company=obj_in_company,
            obj_in_user=obj_in_user,
        )

        if department:
            department_id = str(uuid.uuid4())
            obj_in_department = DepartmentCreate(
                uuid=department_id,
                name=department,
                company_id=company_id,
            )
            obj_in_department_user = DepartmentUserCreate(
                department_id=department_id,
                user_id=user_id,
            )
            crud.department.create(db, obj_in=obj_in_department)
            crud.department_user.create(db, obj_in=obj_in_department_user)

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"新規ユーザーが登録されました\n企業名: {company_name}\n氏名: {first_name + last_name}\nEmail: {email}\n部署名: {department}\n役職: {position}\n電話番号: {phone}",  # noqa
        )

        db.commit()
        db.refresh(company)

        return JSONResponse(content=jsonable_encoder({"company": company}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)


@router.put("/{company_id}", response_model=schemas.company.CompanyResponse)
def update_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    name: str = Body(...),
    plan_id: int = Body(...),
    subscribed_at: Optional[datetime] = Body(default=None),
    renewed_at: Optional[datetime] = Body(default=None),
    scheduled_at: Optional[datetime] = Body(default=None),
    migrate_sds: Optional[bool] = Body(default=False),
    migrate_user: Optional[bool] = Body(default=False),
    convert_company_uuids: Optional[str] = Body(default=None),
    _: User = Depends(deps.is_admin),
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
        prev_plan_id = prev_company.plan_id

        obj_in = CompanyUpdate(
            uuid=company_id,
            name=name,
            phone="",
            customer_id="",
            next_paid_at=None,
            subscribed_at=subscribed_at,
            renewed_at=renewed_at,
            plan_id=plan_id,
            subscription_id="",
        )
        if scheduled_at is not None:
            schedule = CompanyPlanScheduleCreate(
                company_id=company_id,
                next_plan_id=plan_id,
                scheduled_at=scheduled_at,
                migrate_sds=migrate_sds,
                migrate_user=migrate_user,
                convert_company_uuids=convert_company_uuids,
            )
            obj_in = CompanyUpdate(
                uuid=company_id,
                name=name,
                phone="",
                customer_id="",
                next_paid_at=None,
                subscribed_at=subscribed_at,
                renewed_at=renewed_at,
                plan_id=prev_company.plan_id,
                subscription_id="",
                company_plan_schedule=schedule,
            )

        if scheduled_at is None:
            from_uuids = convert_company_uuids.split(",") if convert_company_uuids is not None else []
            models.convert_companies(db, migrate_sds, migrate_user, from_uuids=from_uuids, to_uuid=company_id)

        company = crud.company.update(
            db,
            db_obj=prev_company,
            obj_in=obj_in,
        )
        db.commit()
        db.refresh(company)

        if prev_plan_id != plan_id:
            if scheduled_at is None:
                sendSlackNotification(
                    url=settings.SLACK_WEBHOOK_URL_PLAN,
                    text=f"契約プランが変更されました\n企業名: {name}\n現在のプラン: {PlanId(prev_plan_id).to_string()}\n変更後プラン: {PlanId(plan_id).to_string()}",
                )
            else:
                sendSlackNotification(
                    url=settings.SLACK_WEBHOOK_URL_PLAN,
                    text=f"契約プランの変更がスケジュールされました\n企業名: {name}\n現在のプラン: {PlanId(prev_plan_id).to_string()}\n変更後プラン: {PlanId(plan_id).to_string()}\nプラン変更予定日: {scheduled_at.strftime('%Y年%m月%d日')}",
                )

        return JSONResponse(content=jsonable_encoder(company))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)


@router.delete("/{company_id}", response_model=schemas.company.CompanyResponse)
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

        company = crud.company.delete(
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

        crud.department.delete_company_departments(db, company_id=company_id)

        db.commit()
        db.refresh(company)

        return JSONResponse(content=jsonable_encoder(company))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)


@router.get(
    "/{company_id}/departments",
    response_model=List[schemas.department.DepartmentResponse],
)
def get_company_departments(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        departments = crud.department.get_by_company_id(db=db, company_id=company_id)
        return departments

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="Bad Request",
        )
