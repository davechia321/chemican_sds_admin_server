import os
import re
from datetime import datetime, timedelta
from typing import List

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status
from fastapi.responses import JSONResponse, Response
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.api.api_v1.endpoints.admin.company import update_company_features
from app.constant.enum import CompanyFeatureId
from app.core import auth
from app.core.config import settings
from app.models import User
from app.plugin.cloud_logger import CloudLogger
from app.plugin.slack import sendError, sendSlackNotification, sendSuccess
from app.schemas.company_feature_switch_schedule import (
    CompanyFeatureSwitchSchedulePatch,
)
from app.schemas.company_saml_connection import CompanySAMLConnectionUpdate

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
        planed_schedules = (
            crud.company_feature_switch_schedule.get_all_before_scheduled_at(
                db,
                scheduled_at=checkdate,
            )
        )

        if len(planed_schedules) == 0:
            return Response()

        companies_text = ""

        schedules = []
        for schedule in planed_schedules:
            companies_text += f"\n・{schedule.company.name}({schedule.company.uuid})"
            schedules.append(
                CompanyFeatureSwitchSchedulePatch(
                    id=schedule.id,
                    company_id=schedule.company_id,
                    company_name=schedule.company.name,
                    current_features=[
                        feature.id
                        for feature in schedule.company.company_active_features
                    ],
                    next_features=(
                        schedule.next_active_feature_ids.split(",")
                        if schedule.next_active_feature_ids != ""
                        else []
                    ),
                )
            )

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
                completed_at=datetime.now(),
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
        return JSONResponse(
            content={"detail": "機能制限変更の実行中にエラーが発生しました。"},
            status_code=400,
        )


class CreateCompnaySAMLSettingRequest(BaseModel):
    clerk_org_id: str = Field(..., title="Clerk組織ID", example="org_1234567890")
    domains: List[str] = Field(
        ..., title="SAML設定を適用するドメインリスト", example=["example.com"]
    )
    saml_type: str = Field(..., title="SAMLタイプ", example="azure")
    auto_provisioning_enabled: bool = Field(
        default=False, title="JIT Provisioning有効化", example=False
    )


@router.get("/{company_id}/saml/setting")
def get_company_saml_setting(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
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

        # 会社のSAML接続を取得する
        saml_connection = crud.company_saml_connection.get_by_company_id(
            db,
            company_id=company_id,
        )

        if saml_connection is None:
            return JSONResponse(
                content={"detail": "SAML設定が見つかりません"},
                status_code=404,
            )

        return JSONResponse(
            content={
                "data": {
                    "id": saml_connection.id,
                    "company_id": saml_connection.company_id,
                    "clerk_org_id": saml_connection.clerk_org_id,
                    "domain_list": saml_connection.domains,
                    "saml_type": saml_connection.saml_type,
                    "auto_provisioning_enabled": (
                        saml_connection.auto_provisioning_enabled
                    ),
                    "created_at": (
                        saml_connection.created_at.isoformat()
                        if saml_connection.created_at
                        else None
                    ),
                    "updated_at": (
                        saml_connection.updated_at.isoformat()
                        if saml_connection.updated_at
                        else None
                    ),
                }
            },
            status_code=200,
        )
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"detail": "不正なリクエストです"}, status_code=400)


def validate_saml_setting_payload(clerk_org_id: str, domains: list, saml_type: str):
    allowed_saml_types = {"azure", "okta", "google"}
    if not clerk_org_id or not isinstance(clerk_org_id, str):
        raise HTTPException(
            status_code=422,
            detail="clerk_org_idは必須であり、文字列である必要があります",
        )
    if not isinstance(domains, list) or domains is None or len(domains) == 0:
        raise HTTPException(
            status_code=422, detail="ドメインは空でないリストである必要がありますt"
        )
    if any(not d or not isinstance(d, str) for d in domains):
        raise HTTPException(
            status_code=422, detail="ドメインには空の文字列を含めることはできません"
        )
    if len(set(domains)) != len(domains):
        raise HTTPException(
            status_code=422, detail="ドメインには重複が含まれていてはいけません"
        )
    # ドメイン形式の検証: 有効なドメイン名のみを許可します (RFC 1035 基本チェック)

    domain_regex = re.compile(
        r"^(?=.{1,253}$)(?!-)[A-Za-z0-9-]{1,63}(?<!-)(\.[A-Za-z0-9-]{1,63})+$"
    )
    for d in domains:
        if not domain_regex.match(d):
            raise HTTPException(status_code=422, detail=f"無効なドメイン形式: {d}")
    if saml_type not in allowed_saml_types:
        raise HTTPException(
            status_code=422,
            detail=f"saml_typeは{allowed_saml_types}のいずれかである必要があります",
        )


@router.post("/{company_id}/saml/setting")
def create_company_saml_setting(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    body: CreateCompnaySAMLSettingRequest,
    current_user: User = Depends(deps.is_admin),
):
    try:
        company = crud.company.get_by_uuid(
            db,
            uuid=company_id,
        )

        if company is None:
            return JSONResponse(
                content={"detail": "企業が存在しません"},
                status_code=400,
            )

        # すべてのアクティブな機能をログに記録する
        active_feature_ids = []
        for feature in company.company_active_features:
            active_feature_ids.append(feature.id)

        is_saml_activated = False
        for feature in active_feature_ids:
            if feature == CompanyFeatureId.MANAGE_SAML_AUTHENTICATION.value:
                is_saml_activated = True
                break
        if is_saml_activated is False:
            return JSONResponse(
                content={"detail": "SAMLの機能がONになっていません"},
                status_code=400,
            )

        # 厳格な検証
        try:
            validate_saml_setting_payload(
                body.clerk_org_id, body.domains, body.saml_type
            )
        except HTTPException as ve:
            return JSONResponse(
                content={"detail": ve.detail}, status_code=ve.status_code
            )

        # Check for domain conflicts
        conflicting_domains = crud.company_saml_connection.check_domain_conflicts(
            db,
            company_id=company_id,
            domains=body.domains,
            auto_provisioning_enabled=body.auto_provisioning_enabled,
        )
        if conflicting_domains:
            domains_str = ', '.join(conflicting_domains)
            return JSONResponse(
                content={
                    "detail": (
                        f"以下のドメインは他のテナントで既に使用されています。"
                        f"JIT Provisioningを有効にするには、"
                        f"他のテナントがこのドメインを使用していない必要があります: "
                        f"{domains_str}"
                    ),
                    "conflicting_domains": conflicting_domains,
                },
                status_code=409,
            )

        obj_in_saml_connection = (
            schemas.company_saml_connection.CompanySAMLConnectionCreate(
                company_id=company_id,
                clerk_org_id=body.clerk_org_id,
                domains=body.domains,
                saml_type=body.saml_type,
                auto_provisioning_enabled=body.auto_provisioning_enabled,
            )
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

        # この会社のすべてのユーザーに対して MFA を無効にします (SAML は 2FA と競合します)
        try:
            company_users = crud.user.get_all_by_company_id(db, company_id=company_id)
            user_uuids = [user.uuid for user in company_users]
            if user_uuids:
                result = auth.disable_mfa_for_company_users(user_uuids)
                if result["success"]:
                    cloud_logger.log("info", f"Successfully disabled MFA for {result['disabled_count']} users in company {company_id} after SAML setup")
                else:
                    cloud_logger.log("warning", 
                        f"MFA disable partially failed for company {company_id}: "
                        f"disabled={result['disabled_count']}, failed={result['failed_count']}, "
                        f"not_found={result['not_found_count']}"
                    )
            else:
                cloud_logger.log("info", f"No users found in company {company_id} to disable MFA for")
        except Exception as e:
            # エラーをログに記録しますが、SAML の作成は失敗しません。
            cloud_logger.log("error", f"Failed to disable MFA for company {company_id} users after SAML creation: {str(e)}")
            cloud_logger.log_exception(e)

        return JSONResponse(
            content={
                "data": {
                    "id": company_saml_connection.id,
                    "company_id": company_saml_connection.company_id,
                    "clerk_org_id": company_saml_connection.clerk_org_id,
                    "domain_list": company_saml_connection.domains,
                    "saml_type": company_saml_connection.saml_type,
                    "auto_provisioning_enabled": (
                        company_saml_connection.auto_provisioning_enabled
                    ),
                    "created_at": (
                        company_saml_connection.created_at.isoformat()
                        if company_saml_connection.created_at
                        else None
                    ),
                    "updated_at": (
                        company_saml_connection.updated_at.isoformat()
                        if company_saml_connection.updated_at
                        else None
                    ),
                }
            },
            status_code=200,
        )

    except HTTPException as he:
        db.rollback()
        return JSONResponse(content={"detail": he.detail}, status_code=he.status_code)
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"detail": "不正なリクエストです"}, status_code=400)


@router.put("/{company_id}/saml/setting")
def update_company_saml_setting(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    body: CompanySAMLConnectionUpdate,
    current_user: User = Depends(deps.is_admin),
):
    try:
        company = crud.company.get_by_uuid(db, uuid=company_id)
        if company is None:
            return JSONResponse(
                content={"detail": "企業が存在しません"}, status_code=400
            )
        # 厳格な検証
        try:
            validate_saml_setting_payload(
                body.clerk_org_id, body.domains, body.saml_type
            )
        except HTTPException as ve:
            return JSONResponse(
                content={"detail": ve.detail}, status_code=ve.status_code
            )

        saml_connection = crud.company_saml_connection.get_by_company_id(
            db, company_id=company_id
        )
        if saml_connection is None:
            return JSONResponse(
                content={"detail": "SAML設定が見つかりません"}, status_code=404
            )

        # Check for domain conflicts
        # Use updated values if provided, otherwise use existing values
        updated_domains = body.domains if body.domains is not None else saml_connection.domains
        updated_auto_provisioning = (
            body.auto_provisioning_enabled
            if body.auto_provisioning_enabled is not None
            else saml_connection.auto_provisioning_enabled
        )

        conflicting_domains = crud.company_saml_connection.check_domain_conflicts(
            db,
            company_id=company_id,
            domains=updated_domains,
            auto_provisioning_enabled=updated_auto_provisioning,
        )
        if conflicting_domains:
            domains_str = ', '.join(conflicting_domains)
            return JSONResponse(
                content={
                    "detail": (
                        f"以下のドメインは他のテナントで既に使用されています。"
                        f"JIT Provisioningを有効にするには、"
                        f"他のテナントがこのドメインを使用していない必要があります: "
                        f"{domains_str}"
                    ),
                    "conflicting_domains": conflicting_domains,
                },
                status_code=409,
            )

        updated = crud.company_saml_connection.update(
            db, db_obj=saml_connection, obj_in=body
        )
        db.commit()

        # この会社のすべてのユーザーに対して MFA を無効にします (SAML は 2FA と競合します)
        try:
            company_users = crud.user.get_all_by_company_id(db, company_id=company_id)
            user_uuids = [user.uuid for user in company_users]
            if user_uuids:
                result = auth.disable_mfa_for_company_users(user_uuids)
                if result["success"]:
                    cloud_logger.log("info", f"Successfully disabled MFA for {result['disabled_count']} users in company {company_id} after SAML update")
                else:
                    cloud_logger.log("warning", 
                        f"MFA disable partially failed for company {company_id}: "
                        f"disabled={result['disabled_count']}, failed={result['failed_count']}, "
                        f"not_found={result['not_found_count']}"
                    )
            else:
                cloud_logger.log("info", f"No users found in company {company_id} to disable MFA for")
        except Exception as e:
            # エラーをログに記録しますが、SAML 更新は失敗しません
            cloud_logger.log("error", f"Failed to disable MFA for company {company_id} users after SAML update: {str(e)}")
            cloud_logger.log_exception(e)

        return JSONResponse(
            content={
                "data": {
                    "id": updated.id,
                    "company_id": updated.company_id,
                    "clerk_org_id": updated.clerk_org_id,
                    "domain_list": updated.domains,
                    "saml_type": updated.saml_type,
                    "auto_provisioning_enabled": (
                        updated.auto_provisioning_enabled
                    ),
                    "created_at": (
                        updated.created_at.isoformat() if updated.created_at else None
                    ),
                    "updated_at": (
                        updated.updated_at.isoformat() if updated.updated_at else None
                    ),
                }
            },
            status_code=200,
        )
    except HTTPException as he:
        db.rollback()
        return JSONResponse(content={"detail": he.detail}, status_code=he.status_code)
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"detail": "不正なリクエストです"}, status_code=400)


@router.delete("/{company_id}/saml/setting")
def delete_company_saml_setting(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    current_user: User = Depends(deps.is_admin),
):
    try:
        saml_connection = crud.company_saml_connection.get_by_company_id(
            db, company_id=company_id
        )
        if saml_connection is None:
            return JSONResponse(
                content={"detail": "SAML設定が見つかりません"}, status_code=404
            )

        crud.company_saml_connection.remove(db, id=saml_connection.id)
        db.commit()
        return JSONResponse(
            content={"detail": "SAML設定を削除しました"}, status_code=200
        )
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"detail": "不正なリクエストです"}, status_code=400)
