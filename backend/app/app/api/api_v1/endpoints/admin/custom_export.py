import requests
from typing import Any, List, Optional
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app import crud
from app.api import deps
from app.core.config import settings
from app.plugin.cloud_logger import CloudLogger
from app.models.user import User
from app.models.company_custom_export_format import CompanyCustomExportFormat
from app.models.company import Company

from app.constant.enum import PlanId

router = APIRouter()
cloud_logger = CloudLogger()


class CustomExportRequest(BaseModel):
    company_id: str
    company_name: str
    export_format: str
    custom_format_key: str
    user_first_name: str
    user_last_name: str
    user_email: str
    character_code: str = "utf-8"
    language: str = "ja"


def request_custom_export_api(
    user_first_name: str,
    user_last_name: str,
    user_email: str,
    company_id: str,
    company_name: str,
    company_plan: str,
    export_format: str,
    custom_format_key: str,
    character_code: str = "utf-8",
    language: str = "ja",
):
    """カスタムエクスポートAPIへのリクエストを実行する"""
    logger = CloudLogger()
    logger.log(
        "info",
        f"request_custom_export_api: user_email: {user_email}, company_id: {company_id}, company_name: {company_name}, user_name: {user_last_name} {user_first_name}, export_format: {export_format}, custom_format_key: {custom_format_key}, character_code: {character_code}, language: {language}",
    )
    
    # 外部APIをコール
    export_url = f"{settings.SDS_EXPORT_CREATE_SIMPLE_API}/api/export/custom/csv"
    try:
        response = requests.post(
            export_url,
            headers={"Content-Type": "application/json"},
            json={
                "userFirstName": user_first_name,
                "userLastName": user_last_name,
                "userEmail": user_email,
                "companyId": company_id,
                "companyName": company_name,
                "companyPlan": company_plan,
                "sdsIds": [],  # 空のリスト
                "exportFormat": export_format,
                "customFormatKey": custom_format_key,
                "characterCode": character_code,
                "language": language
            }
        )
        response.raise_for_status()
        logger.log("info", f"Custom export request successful: {response.status_code}")
    except Exception as e:
        logger.log("error", f"Export failed: {e}")
        raise


@router.get("")
def get_custom_export_formats(
    *,
    db: Session = Depends(deps.get_db),
    page: int = 1,
    per_page: int = 25,
    sort_field: str = "sort",
    sort_order: str = "asc",
    search: Optional[str] = None,
    current_user: User = Depends(deps.is_admin),
) -> Any:
    """カスタムエクスポート一覧を取得する"""
    try:
        # CRUDメソッドを使用してデータを取得
        result = crud.company_custom_export_format.get_all_with_company_name(
            db=db,
            page=page,
            per_page=per_page,
            sort_field=sort_field,
            sort_order=sort_order,
            search=search,
        )

        return JSONResponse(content=result)

    except Exception as e:
        cloud_logger.log("error", f"Failed to get custom export formats: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.post("")
def execute_custom_export(
    *,
    db: Session = Depends(deps.get_db),
    body: CustomExportRequest,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(deps.is_admin),
) -> Any:
    """カスタムエクスポートを実行する"""
    try:
        # 企業情報を取得
        company = crud.company.get_by_uuid(db=db, uuid=body.company_id)
        if not company:
            raise HTTPException(status_code=404, detail="Company not found")

        # バックグラウンドタスクとして外部APIを呼び出し
        background_tasks.add_task(
            request_custom_export_api,
            body.user_first_name,
            body.user_last_name,
            body.user_email,
            body.company_id,
            body.company_name,
            PlanId(company.plan_id).to_string(), 
            body.export_format,
            body.custom_format_key,
            body.character_code,
            body.language,
        )
        
        return JSONResponse(
            status_code=200,
            content={"message": "Custom export request submitted successfully"}
        )

    except HTTPException:
        raise
    except Exception as e:
        cloud_logger.log("error", f"Unexpected error in execute_custom_export: {e}")
        raise HTTPException(status_code=500, detail="予期しないエラーが発生しました。")