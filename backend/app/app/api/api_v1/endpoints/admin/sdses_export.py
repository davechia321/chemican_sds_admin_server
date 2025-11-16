import requests
from typing import Any, Optional
from fastapi import APIRouter, BackgroundTasks, Depends, Body
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app import crud
from app.api import deps
from app.core.config import settings
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger

router = APIRouter()
cloud_logger = CloudLogger()


def request_sds_export_api(
    url: str,
    sds_uuid_list: list[str],
    user_id: str,
    company_id: str,
    user_email: str,
    language: Optional[str] = None,
):
    """
    sds_scan_export APIにSDS Excelエクスポートをリクエストする非同期処理
    
    Args:
        url: エクスポートAPIのエンドポイントURL
        sds_uuid_list: エクスポート対象のSDS UUIDリスト
        user_id: リクエストユーザーのUUID
        company_id: 企業のUUID
        user_email: リクエストユーザーのメールアドレス
        language: エクスポート言語 (ja or en)
    """
    logger = CloudLogger()
    logger.log(
        "info",
        f"request_sds_export_api: {url}, sds_uuid_list count: {len(sds_uuid_list)}, "
        f"user_id: {user_id}, company_id: {company_id}, user_email: {user_email}, language: {language}",
    )
    try:
        response = requests.post(
            url,
            headers={"Content-Type": "application/json"},
            json={
                "sds_uuid_list": sds_uuid_list,
                "user_id": user_id,
                "company_id": company_id,
                "user_email": user_email,
                "language": language,
            },
            timeout=30,
        )
        response.raise_for_status()
        logger.log("info", f"SDS Excel export request successful for company: {company_id}")
    except requests.exceptions.Timeout:
        logger.log("error", f"Excel export request timeout for company: {company_id}")
    except requests.exceptions.RequestException as e:
        logger.log("error", f"Excel export request failed for company {company_id}: {e}")
    except Exception as e:
        logger.log("error", f"Unexpected error in Excel export request for company {company_id}: {e}")


@router.post("/{company_id}/sdses/export", response_model=dict)
async def export_company_sdses(
    *,
    background_tasks: BackgroundTasks,
    db: Session = Depends(deps.get_db),
    company_id: str,
    language: str = Body(..., description="エクスポート言語 (ja or en)"),
    user_email: str = Body(..., description="ユーザーのメールアドレス"),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    """
    管理者が企業のSDS一覧をExcelエクスポートするエンドポイント
    
    - 指定された企業に紐づくすべてのSDSをエクスポート
    - Golang APIに非同期でリクエストを送信
    - エクスポート完了後、指定されたメールアドレスにダウンロードURLが送信される
    
    Args:
        company_id: エクスポート対象の企業UUID
        language: エクスポート言語 (ja または en)
        user_email: エクスポート完了通知を送信するメールアドレス
    """
    try:
        # 企業の存在確認
        company = crud.company.get_by_uuid(db=db, uuid=company_id)
        if company is None:
            return JSONResponse(
                status_code=404,
                content={"detail": "企業が見つかりません"},
            )

        # 言語のバリデーション
        if language not in ["ja", "en"]:
            return JSONResponse(
                status_code=400,
                content={"detail": "言語は 'ja' または 'en' を指定してください"},
            )

        # 企業に紐づくすべてのSDSのUUIDを取得
        sds_list = crud.sds.get_all_by_company_id(db=db, company_id=company_id)
        sds_uuid_list = [sds.uuid for sds in sds_list if sds.uuid]

        if not sds_uuid_list:
            return JSONResponse(
                status_code=400,
                content={"detail": "この企業にはエクスポート可能なSDSがありません"},
            )

        cloud_logger.log(
            "info",
            f"Admin SDS export initiated: company_id={company_id}, "
            f"sds_count={len(sds_uuid_list)}, language={language}, user_email={user_email}",
        )

        # sds_scan_export APIに非同期でエクスポートリクエストを送信
        export_url = f"{settings.SDS_GOLANG_API}/companies/{company_id}/users/{current_user.uuid}/export"
        
        background_tasks.add_task(
            request_sds_export_api,
            export_url,
            sds_uuid_list,
            current_user.uuid,
            company_id,
            user_email,
            language,
        )

        return JSONResponse(
            status_code=200,
            content={
                "message": "エクスポートを受け付けました",
                "email": user_email,
            },
        )

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        cloud_logger.log(
            "error",
            f"SDS export failed for company {company_id}: {str(e)}",
        )
        return JSONResponse(
            status_code=500,
            content={"detail": "エクスポート処理でエラーが発生しました"},
        )
