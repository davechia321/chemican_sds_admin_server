import base64
import os
import uuid
from datetime import datetime, timedelta
from typing import Any, List, Optional

from app import crud, libs, schemas
from app.api import deps
from app.constant.enum import CompanyFeatureId, PlanId, RoleId, CountryCode
from app.core import auth
from app.core.config import settings
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.plugin.slack import sendError, sendSlackNotification, sendSuccess
from app.schemas import (
    BlockedUserBulkCreate,
    CompanyFeatureSwitchScheduleCreate,
    CompanyFeatureSwitchScheduleResponse,
    DepartmentCreate,
    DepartmentUserCreate
)
from app.schemas.company import CompanyCreate, CompanyUpdate
from app.schemas.company_plan_schedule import (
    CompanyPlanSchedule,
    CompanyPlanScheduleCreate,
)
from app.schemas.user import UserCreate
from fastapi import APIRouter, Body, Depends, Query, status, BackgroundTasks
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse, Response
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt
from app.libs.password import satisfy_password_complexity
from pydantic import BaseModel, Field, field_validator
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
    search_query: Optional[str] = Query(None),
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
            search_query=search_query,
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
    searchQuery: Optional[str] = Query(None),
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
            searchQuery=searchQuery,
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


@router.get("/summaries/count", response_model=CountCompanies)
def count_companies(
    *,
    db: Session = Depends(deps.get_db),
    searchQuery: Optional[str] = Query(None),
    _: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        result = crud.company.count_company_summaries(db, searchQuery)

        return JSONResponse(content=jsonable_encoder({"total": result}))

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

        return JSONResponse(content=jsonable_encoder({"total": result}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="Bad Request",
        )


@router.get("/{company_id}", response_model=schemas.company.CompanyDetailResponse)
def get_company_detail(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    current_user: User = Depends(deps.is_admin),
):
    try:
        company = crud.company.get_company_detail(db, uuid=company_id)
        if company is None:
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content="Bad Request",
            )
        return company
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
    country_code: Optional[str] = Body(CountryCode.JP.value),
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
            country_code=country_code,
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
        return JSONResponse(content={"detail": "不正なリクエストです"}, status_code=400)


class CreateCompnayWithUserRequest(BaseModel):
    first_name: str
    last_name: str
    middle_name: str
    password: str = Field("11AAaa!!", min_length=8)
    company_name: str
    email: EmailStr
    plan_id: int
    department: str = Field("")
    position: str
    phone: str
    subscribed_at: Optional[datetime]
    renewed_at: Optional[datetime]

    @field_validator("password")
    def validate_password(cls, v: str) -> str:
        return satisfy_password_complexity(v)


@router.post("/users", response_model=AdminCreateCompanyWithUser)
def create_company_with_user(
    *,
    db: Session = Depends(deps.get_db),
    body: CreateCompnayWithUserRequest,
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        user = crud.user.get_by_email(db, email=body.email)
        if user:
            return JSONResponse(
                content={
                    "detail": "このメールアドレスは登録済みです。メールアドレスに間違いがないかご確認ください。"
                },
                status_code=400,
            )

        company_id = str(uuid.uuid4())
        user_id = str(uuid.uuid4())

        obj_in_company = CompanyCreate(
            uuid=company_id,
            name=body.company_name,
            phone="",
            customer_id="",
            next_paid_at=None,
            subscribed_at=body.subscribed_at,
            renewed_at=body.renewed_at,
            plan_id=body.plan_id,
            subscription_id="",
        )
        obj_in_user = UserCreate(
            uuid=user_id,
            first_name=body.first_name,
            last_name=body.last_name,
            middle_name=body.middle_name,
            email=body.email,
            company_id=company_id,
            password=body.password,
            is_active=True,
            role_id=RoleId.USER_ADMIN,
            position=body.position,
            phone=body.phone,
        )

        company = crud.company.create_with_user(
            db,
            obj_in_company=obj_in_company,
            obj_in_user=obj_in_user,
        )

        if body.department:
            department_id = str(uuid.uuid4())
            obj_in_department = DepartmentCreate(
                uuid=department_id,
                name=body.department,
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
            text=f"新規ユーザーが登録されました\n企業名: {body.company_name}\n氏名: {body.first_name + body.last_name}\nEmail: {body.email}\n部署名: {body.department}\n役職: {body.position}\n電話番号: {body.phone}",  # noqa
        )

        user = crud.user.get(
            db,
            uuid=user_id,
        )

        auth.create_clerk_user(
            user_uuid=user_id,
            company_uuid=company_id,
            email=body.email,
            hashed_password=user.hashed_password,
        )

        db.commit()
        db.refresh(company)

        return JSONResponse(content=jsonable_encoder({"company": company}))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"detail": "不正なリクエストです"}, status_code=400)


@router.put("/{company_id}", response_model=schemas.company.CompanyResponse)
def update_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    name: str = Body(...),
    country_code: Optional[str] = Body(default=CountryCode.JP.value),
    plan_id: int = Body(...),
    attachment_limit_id: int = Body(...),
    subscribed_at: Optional[datetime] = Body(default=None),
    renewed_at: Optional[datetime] = Body(default=None),
    scheduled_at: Optional[datetime] = Body(default=None),
    migrate_sds: Optional[bool] = Body(default=False),
    migrate_user: Optional[bool] = Body(default=False),
    convert_company_uuids: Optional[str] = Body(default=None),
    background_tasks: BackgroundTasks,
    _: User = Depends(deps.is_admin),
) -> Any:
    try:
        prev_company = crud.company.get_with_schedule(
            db,
            uuid=company_id,
        )
        if prev_company is None:
            return JSONResponse(
                content={"detail": "企業が存在しません"},
                status_code=400,
            )
        for prev_schedule in prev_company.company_plan_schedules:
            if prev_schedule.deleted_at is None:
                return JSONResponse(
                    content={"detail": "すでにプラン変更がスケジュールされています"},
                    status_code=400,
                )
        prev_plan_id = prev_company.plan_id
        prev_attachment_number = prev_company.attachment_limit_id
        next_attachment_number = attachment_limit_id
        obj_in = CompanyUpdate(
            uuid=company_id,
            name=name,
            phone="",
            customer_id="",
            next_paid_at=None,
            subscribed_at=subscribed_at,
            renewed_at=renewed_at,
            country_code=country_code,
            plan_id=plan_id,
            attachment_limit_id=attachment_limit_id,
            subscription_id="",
        )
        if scheduled_at is not None:
            schedule = CompanyPlanScheduleCreate(
                company_id=company_id,
                next_plan_id=plan_id,
                next_attachment_limit_id=attachment_limit_id,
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
                attachment_limit_id=prev_company.attachment_limit_id,
                subscription_id="",
                company_plan_schedule=schedule,
            )

        if scheduled_at is None:
            from_uuids = (
                convert_company_uuids.split(",")
                if convert_company_uuids is not None
                else []
            )
            for from_uuid in from_uuids:
                libs.merge_company(
                    db,
                    migrate_sds,
                    migrate_user,
                    from_company_id=from_uuid,
                    to_company_id=company_id,
                    background_tasks=background_tasks,
                )

        company = crud.company.update(
            db,
            db_obj=prev_company,
            obj_in=obj_in,
        )
        db.commit()
        db.refresh(company)

        # Slack通知
        migrate_text = ""
        if migrate_sds or migrate_user:
            migrate_text += "\nデータ移行:"
            if migrate_sds:
                migrate_text += "\n・SDS移行"
            if migrate_user:
                migrate_text += "\n・ユーザー移行"
            from_uuids = (
                convert_company_uuids.split(",")
                if convert_company_uuids is not None
                else []
            )
            if len(from_uuids) > 0:
                migrate_text += "\n移行企業UUID:"
                for from_uuid in from_uuids:
                    migrate_text += f"\n・{from_uuid}"

        if prev_plan_id != plan_id:
            prev_plan_amount = libs.get_plan_max_upload_amount(prev_plan_id)
            next_plan_amount = libs.get_plan_max_upload_amount(plan_id)
            common_text = (
                f"\n企業名: {name}\nUUID: {company_id}"
                + f"\n現在のプラン: {PlanId(prev_plan_id).to_string()}({prev_plan_amount}),添付ファイル{prev_attachment_number}個"
                + f"\n変更後プラン: {PlanId(plan_id).to_string()}({next_plan_amount}),添付ファイル{next_attachment_number}個"
            )
            if scheduled_at is None:
                sendSuccess(
                    url=settings.SLACK_WEBHOOK_URL_PLAN,
                    text=f"契約プランが変更されました{common_text}{migrate_text}",
                )
            else:
                sendSuccess(
                    url=settings.SLACK_WEBHOOK_URL_PLAN,
                    text=f"契約プランの変更がスケジュールされました{common_text}\nプラン変更予定日: {scheduled_at.strftime('%Y年%m月%d日')}{migrate_text}",
                )
        elif len(migrate_text) > 0:
            sendSuccess(
                url=settings.SLACK_WEBHOOK_URL_PLAN,
                text=f"企業のデータ移行が行われました\n企業名: {name}\nUUID: {company_id}\n{migrate_text}",
            )

        return JSONResponse(content=jsonable_encoder(company))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"detail": "不正なリクエストです"}, status_code=400)


@router.patch("/scheduled-plan-changes")
def execute_scheduled_plan_changes(
    *,
    authorization: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
    db: Session = Depends(deps.get_db),
    background_tasks: BackgroundTasks,
) -> Any:
    try:
        access_payload = {
            "token_type": "access_token",
            "project": os.environ["PROJECT_NAME"],
        }
        access_token = jwt.encode(
            access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
        )

        if authorization.credentials != access_token:
            return JSONResponse(
                content={"detail": "トークン不一致です"}, status_code=401
            )

        # 対象のスケジュール一覧を取得
        # MEMO: 本来はUTCで実行するべきだが、日本時間で実行する
        checkdate = datetime.utcnow() + timedelta(hours=9)
        companies = crud.company.get_all_before_scheduled_at(
            db, scheduled_at=checkdate)

        if len(companies) == 0:
            return Response()

        companies_text = ""
        for company in companies:
            companies_text += f"\n・{company.name}({company.uuid})"
        sendSuccess(
            url=settings.SLACK_WEBHOOK_URL_PLAN,
            text=f"以下の企業の契約プラン変更を実行します{companies_text}",
        )

        # プラン変更
        # TODO: 1企業ごとの非同期実行が望ましい
        for company in companies:
            schedule: CompanyPlanSchedule = None
            for v in company.company_plan_schedules:
                if v.deleted_at is None:
                    schedule = v
                    break
            if schedule is None:
                raise Exception(
                    f"スケジュール対象ではない企業ID:{company.uuid}が呼ばれました"
                )
            from_uuids = (
                schedule.convert_company_uuids.split(",")
                if schedule.convert_company_uuids is not None
                else []
            )
            prev_plan_id = company.plan_id
            prev_attachment_number = company.attachment_limit_id
            next_attachment_number = schedule.next_attachment_limit_id
            for from_uuid in from_uuids:
                libs.merge_company(
                    db,
                    schedule.migrate_sds,
                    schedule.migrate_user,
                    from_company_id=from_uuid,
                    to_company_id=schedule.company_id,
                    background_tasks=background_tasks,
                )

            now = datetime.now()
            updated_company = crud.company.scheduled_plan_change(
                db,
                uuid=company.uuid,
                plan_id=schedule.next_plan_id,
                attachment_limit_id=schedule.next_attachment_limit_id,
                deleted_at=now,
            )
            db.commit()

            # Slack通知
            migrate_text = ""
            if schedule.migrate_sds or schedule.migrate_user:
                migrate_text += "\nデータ移行:"
                if schedule.migrate_sds:
                    migrate_text += "\n・SDS移行"
                if schedule.migrate_user:
                    migrate_text += "\n・ユーザー移行"
                if len(from_uuids) > 0:
                    migrate_text += "\n移行企業UUID:"
                    for from_uuid in from_uuids:
                        migrate_text += f"\n・{from_uuid}"
            prev_plan_amount = libs.get_plan_max_upload_amount(prev_plan_id)
            next_plan_amount = libs.get_plan_max_upload_amount(
                updated_company.plan_id)
            common_text = (
                f"\n企業名: {updated_company.name}\nUUID: {updated_company.uuid}"
                + f"\n変更前プラン: {PlanId(prev_plan_id).to_string()}({prev_plan_amount}),添付ファイル{prev_attachment_number}個"
                + f"\n現在のプラン: {PlanId(updated_company.plan_id).to_string()}({next_plan_amount}),添付ファイル{next_attachment_number}個"
            )
            sendSuccess(
                url=settings.SLACK_WEBHOOK_URL_PLAN,
                text=f"スケジュールされた契約プラン変更が実行されました{common_text}{migrate_text}",
            )

        return JSONResponse(content=jsonable_encoder({"result count": len(companies)}))

    except Exception as e:
        sendError(
            url=settings.SLACK_WEBHOOK_URL_PLAN,
            text="契約プラン変更のスケジュールが失敗しました",
        )
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"detail": "契約プラン変更失敗"}, status_code=400)


@router.delete("/{company_id}", response_model=schemas.company.CompanyResponse)
def delete_company(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    current_user: User = Depends(deps.is_admin),
    background_tasks: BackgroundTasks,
) -> Any:
    try:
        prev_company = crud.company.get(
            db,
            uuid=company_id,
        )
        if prev_company is None:
            return JSONResponse(
                content={"detail": "企業が存在しません"},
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
        crud.company_periodic_export_setting.delete_all_by_company_id(
            db, company_id=company_id)

        background_tasks.add_task(
            auth.delete_clerk_users,
            user_uuids=[user.uuid for user in prev_company.users],
        )

        db.commit()
        db.refresh(company)

        return JSONResponse(content=jsonable_encoder(company))

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"detail": "不正なリクエストです"}, status_code=400)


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
        departments = crud.department.get_by_company_id(
            db=db, company_id=company_id)
        return departments

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="Bad Request",
        )


@router.get(
    "/{company_id}/company_features/schedules",
    response_model=List[CompanyFeatureSwitchScheduleResponse]
)
def get_company_feature_switch_schedule(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str,
    current_user: User = Depends(deps.is_admin),
):
    try:
        scheduled_data = crud.company_feature_switch_schedule.get_scheduled_by_company_id(
            db, company_id)
        response = [CompanyFeatureSwitchScheduleResponse(
            id=data.id,
            company_id=data.company_id,
            next_active_feature_ids=data.next_active_feature_ids.split(
                ",") if data.next_active_feature_ids else [],
            scheduled_at=data.scheduled_at,
            completed_at=data.completed_at,
            deleted_at=data.deleted_at,
        ) for data in scheduled_data]
        return response
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="Bad Request",
        )


@router.delete(
    "/{company_id}/company_features/schedules/{schedule_id}",
)
def delete_company_feature_switch_schedule(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str,
    schedule_id: int,
    current_user: User = Depends(deps.is_admin),
):
    try:
        crud.company_feature_switch_schedule.delete(
            db, schedule_id=schedule_id, company_id=company_id)
        db.commit()
        return JSONResponse(content={"detail": "Success"})
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="Bad Request",
        )


def update_company_features(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str,
    company_features: List[str],
    background_tasks: BackgroundTasks,
):
    crud.company_active_feature.delete_all_by_company_id(
        db, company_id=company_id)
    crud.company_active_feature.create_bulk(
        db, company_id=company_id, company_features=company_features
    )

    # IPアドレス管理は未設定に戻る
    if CompanyFeatureId.MANAGE_IP_ADDRESS.value not in company_features:
        crud.whitelist_ip.delete_company_whitelist_ips(
            db, company_id=company_id)
    # ユーザー権限管理は管理者に戻る
    if CompanyFeatureId.MANAGE_USER_PERMISSION.value not in company_features:
        crud.user.bulk_update_role_by_company_id(
            db, company_id=company_id, role_id=RoleId.USER_ADMIN
        )
    # チェックリストは特定のもの以外は更新停止になる
    if CompanyFeatureId.CREATE_CHECKLIST.value not in company_features:
        crud.dynamic_list.suspend_by_disabling_feature(
            db, company_id=company_id,
        )
    # SMS認証は未設定に戻す
    if CompanyFeatureId.MANAGE_SMS_AUTHENTICATION.value not in company_features:
        crud.user.bulk_update_reset_tfa_phone_number_by_company_id(
            db, company_id=company_id
        )
    # 定期エクスポート設定スケジュールの削除（無効化）
    if CompanyFeatureId.MANAGE_PERIODIC_EXPORT.value not in company_features:
        crud.company_periodic_export_setting.disable_all_by_company_id(
            db, company_id=company_id
        )
    # マイフィルターを削除する
    if CompanyFeatureId.MANAGE_SEARCH_CRITERIA.value not in company_features:
        crud.user_search_criteria.delete_by_company_id(
            db=db, company_id=company_id)
    
    # 2段階認証を強制設定を削除する
    if CompanyFeatureId.ENFORCE_2FA.value not in company_features:
        crud.company_feature_enforce_2fa.disable_feature(
            db=db, company_id=company_id)
        

    # Delete all Clerk sessions related to this company
    user_ids = crud.company.get_company_users(db=db, company_id=company_id)
    user_ids = [user.uuid for user in user_ids]
    background_tasks.add_task(
        auth.logout_clerk_users,
        user_uuids=user_ids,
    )

    db.flush()


class UpdateActiveCompanyFeatureBody(BaseModel):
    company_features: List[str] = Field(default=[])
    scheduled_at: Optional[datetime] = None

    @field_validator("company_features")
    def validate_company_features(cls, value):
        for feature in value:
            if feature not in CompanyFeatureId.get_values():
                raise ValueError('Invalid company feature')
        return value


@router.put("/{company_id}/active_features")
def update_active_company_feature(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str,
    body: UpdateActiveCompanyFeatureBody = Body(...),
    current_user: User = Depends(deps.is_admin),
    background_tasks: BackgroundTasks,
):
    if CompanyFeatureId.ENFORCE_2FA.value in body.company_features and CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value not in body.company_features:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"detail": "2要素認証とSAML認証は同時に有効化できません。"},
        )
    
    try:
        # 予約の場合はスケジュールのみを登録する
        if body.scheduled_at is not None:
            # 同日ですでに予約がある場合はエラー
            schedules = crud.company_feature_switch_schedule.get_scheduled_by_company_id(
                db, company_id)
            for schedule in schedules:
                if schedule.scheduled_at.date() == body.scheduled_at.date():
                    return JSONResponse(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        content={"detail": "同日の予約がすでに存在します。"},
                    )

            crud.company_feature_switch_schedule.create(
                db,
                obj_in=CompanyFeatureSwitchScheduleCreate(
                    company_id=company_id,
                    next_active_feature_ids=",".join(
                        sorted(body.company_features)),
                    scheduled_at=body.scheduled_at,
                )
            )
            db.commit()
            return JSONResponse(content={"detail": "Success"})

        update_company_features(
            db=db, company_id=company_id, company_features=body.company_features, background_tasks=background_tasks
        )
        db.commit()

        return JSONResponse(content={"detail": "Success"})
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="Bad Request",
        )
