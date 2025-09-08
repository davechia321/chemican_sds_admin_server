from datetime import datetime, timedelta
import os
from typing import List

from fastapi import APIRouter, Depends, status, BackgroundTasks
from fastapi.responses import JSONResponse, Response
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.api.api_v1.endpoints.admin.company import update_company_features
from app.constant.enum import CompanyFeatureId
from app.core.config import settings
from app.models import User
from app.plugin.cloud_logger import CloudLogger
from app.plugin.slack import sendError, sendSlackNotification, sendSuccess
from app.schemas.company_feature_switch_schedule import CompanyFeatureSwitchSchedulePatch

router = APIRouter()
cloud_logger = CloudLogger()


@router.get("", response_model=List[schemas.company_feature.CompanyFeatureResponse])
def get_company_features(
    *,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_admin),
):
    try:
        return crud.company_feature.get_all(db=db)
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content="Bad Request",
        )


@router.patch("/execute_scheduled")
def execute_scheduled_company_features_change(
    *,
    authorization: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
    db: Session = Depends(deps.get_db),
    background_tasks: BackgroundTasks,
):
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
        planed_schedules = crud.company_feature_switch_schedule.get_all_before_scheduled_at(
            db, scheduled_at=checkdate)

        if len(planed_schedules) == 0:
            return Response()

        companies_text = ""

        schedules = []
        for schedule in planed_schedules:
            companies_text += f"\n・{schedule.company.name}({schedule.company.uuid})"
            schedules.append(CompanyFeatureSwitchSchedulePatch(
                id=schedule.id,
                company_id=schedule.company_id,
                company_name=schedule.company.name,
                current_features=[
                    feature.id for feature in schedule.company.company_active_features],
                next_features=schedule.next_active_feature_ids.split(
                    ",") if schedule.next_active_feature_ids != "" else [],
            ))

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_PLAN,
            text=f"以下の企業の機能変更を実行します{companies_text}",
        )

        # 機能制限変更
        # TODO: 1企業ごとの非同期実行が望ましい
        for schedule in schedules:
            completed_text = f"企業名: {schedule.company_name}({schedule.company_id})"
            completed_text += f"\n変更前: {','.join(schedule.current_features)}"
            completed_text += f"\n変更後: {','.join(schedule.next_features)}"

            update_company_features(
                db=db,
                company_id=schedule.company_id,
                company_features=schedule.next_features,
                background_tasks=background_tasks,
            )

            crud.company_feature_switch_schedule.update_completed_at(
                db=db,
                id=schedule.id,
                company_id=schedule.company_id,
                completed_at=datetime.now()
            )
            db.commit()

            sendSuccess(
                url=settings.SLACK_WEBHOOK_URL_PLAN,
                text=f"スケジュールされた機能制限変更が実行されました。\n{completed_text}",
            )

        return JSONResponse(content={"result count": len(schedules)})

    except Exception as e:
        sendError(
            url=settings.SLACK_WEBHOOK_URL_PLAN,
            text="機能制限変更の実行中にエラーが発生しました。",
        )
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"detail": "機能制限変更の実行中にエラーが発生しました。"}, status_code=400)


class CreateCompnaySAMLSettingRequest(BaseModel):
    clerk_org_id: str = Field(..., title="Clerk組織ID", example="org_1234567890")
    domain_list: List[str] = Field(..., title="SAML設定を適用するドメインリスト", example=["example.com"])
    saml_type: str = Field(..., title="SAMLタイプ", example="azure")


@router.post("/{company_id}/saml/setting", response_model=AdminCreateCompanyWithUser)
def create_company_saml_setting(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    body: CreateCompnaySAMLSettingRequest,
    current_user: User = Depends(deps.is_admin),
):
    try:
        company = crud.company.get(
            db,
            uuid=company_id,
        )
        if company is None:
            return JSONResponse(
                content={"detail": "企業が存在しません"},
                status_code=400,
            )

        is_saml_activated = False
        for feature in company.company_active_features:
            if feature.id == CompanyFeatureId.MANAGE_SAML_AUTHENTICATION:
                is_saml_activated = True
        if is_saml_activated is False:
            return JSONResponse(
                content={"detail": "SAMLの機能がONになっていません"},
                status_code=400,
            )

        obj_in_saml_connection = schemas.company_saml_connection.CompanySAMLConnectionCreate(
            company_id=company_id,
            clerk_org_id=body.clerk_org_id,
            domains=body.domain_list,
        )
        
        company_saml_connection = crud.company_saml_connection.create(
            db,
            obj_in=obj_in_saml_connection,
        )
        if company_saml_connection is None:
            return JSONResponse(
                content={"detail": "SAML設定の作成に失敗しました"},
                status_code=400,
            )

        db.commit()
        db.refresh(company)

        return JSONResponse(content="SAML設定を作成しました", stasus_code=200)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"detail": "不正なリクエストです"}, status_code=400)
