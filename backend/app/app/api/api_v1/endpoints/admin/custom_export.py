import requests
from typing import Any, Optional
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Response, status
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app import crud, schemas
from app.api import deps
from app.core.config import settings
from app.plugin.cloud_logger import CloudLogger
from app.models.user import User

from app.constant.enum import PlanId

router = APIRouter()
cloud_logger = CloudLogger()
DUPLICATE_ERROR_MESSAGE = "同じ会社と識別子の組み合わせは既に登録されています。"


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


def _parse_custom_export_format_id(raw_id: str) -> Optional[tuple[str, str]]:
    try:
        company_id, custom_format_key = raw_id.split("_", 1)
        if not company_id or not custom_format_key:
            raise ValueError("missing component")
    except ValueError:
        return None
    return company_id, custom_format_key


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


@router.post(
    "/create",
    response_model=schemas.CustomExportFormatResponse,
    status_code=status.HTTP_200_OK,
)
def create_custom_export_format(
    *,
    db: Session = Depends(deps.get_db),
    body: schemas.CustomExportFormatCreate,
    current_user: User = Depends(deps.is_admin),
) -> schemas.CustomExportFormatResponse:
    company = crud.company.get_by_uuid(db=db, uuid=body.company_id)
    if not company:
        raise HTTPException(status_code=404, detail="company_not_found")

    existing = crud.company_custom_export_format.get_by_company_id_and_custom_format_key(
        db=db,
        company_id=body.company_id,
        custom_format_key=body.custom_format_key,
        include_deleted=True,
    )
    if existing and existing.deleted_at is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=DUPLICATE_ERROR_MESSAGE,
        )

    try:
        if existing and existing.deleted_at is not None:
            entity = crud.company_custom_export_format.restore_from_soft_delete(
                db=db,
                db_obj=existing,
                obj_in=body,
            )
            log_event = "custom_export_format_restored"
        else:
            entity = crud.company_custom_export_format.create_with_validation(
                db=db,
                obj_in=body,
            )
            log_event = "custom_export_format_created"
        db.commit()
        cloud_logger.log(
            "info",
            log_event,
            f"user={getattr(current_user, 'email', 'unknown')}",
            f"company_id={entity.company_id}",
            f"file_format={entity.file_format}",
            f"export_format={entity.export_format}",
            f"sort={entity.sort}",
            f"custom_format_key={entity.custom_format_key}",
        )
        return schemas.CustomExportFormatResponse(
            id=f"{entity.company_id}_{entity.custom_format_key}",
            company_id=entity.company_id,
            company_name=company.name,
            file_format=entity.file_format,
            export_format=entity.export_format,
            sort=entity.sort,
            custom_format_key=entity.custom_format_key,
            created_at=entity.created_at,
            updated_at=entity.updated_at,
        )
    except IntegrityError as exc:
        db.rollback()
        cloud_logger.log("warning", f"custom_export_format_duplicate: {exc}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=DUPLICATE_ERROR_MESSAGE,
        )
    except HTTPException:
        db.rollback()
        raise
    except Exception as exc:  # pragma: no cover
        db.rollback()
        cloud_logger.log_exception(exc)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="custom_export_format_create_failed",
        )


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


@router.delete(
    "/{custom_export_format_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_custom_export_format(
    *,
    custom_export_format_id: str,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_manager_and_more),
) -> Response:
    parsed = _parse_custom_export_format_id(custom_export_format_id)
    if parsed is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="invalid_custom_export_format_id",
        )
    company_id, custom_format_key = parsed
    entity = crud.company_custom_export_format.get_by_company_id_and_custom_format_key(
        db=db,
        company_id=company_id,
        custom_format_key=custom_format_key,
    )
    if not entity:
        raise HTTPException(status_code=404, detail="custom_export_format_not_found")

    try:
        crud.company_custom_export_format.soft_delete(db=db, db_obj=entity)
        db.commit()
        cloud_logger.log(
            "info",
            "custom_export_format_deleted",
            f"user={getattr(current_user, 'email', 'unknown')}",
            f"company_id={entity.company_id}",
            f"custom_export_format_id={custom_export_format_id}",
        )
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    except Exception as exc:  # pragma: no cover
        db.rollback()
        cloud_logger.log_exception(exc)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="custom_export_format_delete_failed",
        )
