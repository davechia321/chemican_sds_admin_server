"""
dbt Preview API エンドポイント
"""
import logging
from typing import Any, Optional
from fastapi import APIRouter, HTTPException, BackgroundTasks, Depends
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session
from io import StringIO

from app.api.deps import get_current_active_user, get_db
from app.models.user import User
from app.plugin.dbt_preview_client import dbt_preview_client

logger = logging.getLogger(__name__)

router = APIRouter()


class DbtPreviewRequest(BaseModel):
    """dbtプレビューリクエスト"""
    dynamic_list_id: str
    query: str
    company_id: Optional[str] = None
    dbt_types: Optional[list] = None


class DbtPreviewResponse(BaseModel):
    """dbtプレビューレスポンス"""
    session_id: str
    status: str
    message: str


class SessionStatusResponse(BaseModel):
    """セッションステータスレスポンス"""
    session_id: str
    status: str
    created_at: str
    updated_at: Optional[str] = None
    expires_at: str
    error_message: Optional[str] = None


@router.post("/create-session", response_model=DbtPreviewResponse)
async def create_dbt_preview_session(
    request: DbtPreviewRequest,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
) -> Any:
    """
    dbtプレビューセッションを作成
    """
    try:
        logger.info(f"Creating dbt preview session for dynamic_list_id: {request.dynamic_list_id} by user: {current_user.id}")
        
        result = await dbt_preview_client.trigger_preview_session(
            dynamic_list_id=request.dynamic_list_id,
            query=request.query,
            company_id=request.company_id,
            user_id=str(current_user.id),
            dbt_types=request.dbt_types
        )
        
        return DbtPreviewResponse(
            session_id=result["session_id"],
            status=result["status"],
            message=result["message"]
        )
        
    except Exception as e:
        logger.error(f"Failed to create dbt preview session: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to create preview session: {str(e)}"
        )


@router.get("/session/{session_id}/status", response_model=SessionStatusResponse)
async def get_session_status(
    session_id: str,
    current_user: User = Depends(get_current_active_user)
) -> Any:
    """
    セッションのステータスを取得
    """
    try:
        result = await dbt_preview_client.get_session_status(session_id)
        
        return SessionStatusResponse(
            session_id=result["session_id"],
            status=result["status"],
            created_at=result["created_at"],
            updated_at=result.get("updated_at"),
            expires_at=result["expires_at"],
            error_message=result.get("error_message")
        )
        
    except Exception as e:
        logger.error(f"Failed to get session status: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to get session status: {str(e)}"
        )


@router.get("/session/{session_id}/results")
async def get_session_results(
    session_id: str,
    format: str = "json",
    limit: int = 1000,
    current_user: User = Depends(get_current_active_user)
) -> Any:
    """
    セッション結果を取得
    """
    try:
        result = await dbt_preview_client.get_session_results(
            session_id=session_id,
            format=format,
            limit=limit
        )
        
        if format == "csv":
            # CSV形式の場合はStreamingResponseで返す
            csv_content = result.get("content", "")
            filename = result.get("filename", f"preview_results_{session_id}.csv")
            
            def iter_csv():
                yield csv_content
            
            return StreamingResponse(
                iter_csv(),
                media_type="text/csv",
                headers={"Content-Disposition": f"attachment; filename={filename}"}
            )
        else:
            # JSON形式の場合
            return result
        
    except Exception as e:
        logger.error(f"Failed to get session results: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to get session results: {str(e)}"
        )


@router.post("/execute-and-wait/{dynamic_list_id}")
async def execute_dbt_preview_and_wait(
    dynamic_list_id: str,
    request: DbtPreviewRequest,
    max_wait_time: int = 300,
    current_user: User = Depends(get_current_active_user)
) -> Any:
    """
    dbtプレビューを実行して完了まで待機
    """
    try:
        logger.info(f"Executing dbt preview and waiting for dynamic_list_id: {dynamic_list_id} by user: {current_user.id}")
        
        result = await dbt_preview_client.execute_and_wait(
            dynamic_list_id=dynamic_list_id,
            query=request.query,
            company_id=request.company_id,
            user_id=str(current_user.id),
            dbt_types=request.dbt_types,
            max_wait_time=max_wait_time
        )
        
        return result
        
    except Exception as e:
        logger.error(f"Failed to execute dbt preview: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to execute preview: {str(e)}"
        )


@router.post("/execute-background/{dynamic_list_id}")
async def execute_dbt_preview_background(
    dynamic_list_id: str,
    request: DbtPreviewRequest,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_active_user)
) -> Any:
    """
    dbtプレビューをバックグラウンドで実行
    """
    try:
        logger.info(f"Starting background dbt preview for dynamic_list_id: {dynamic_list_id} by user: {current_user.id}")
        
        # セッションを作成
        result = await dbt_preview_client.trigger_preview_session(
            dynamic_list_id=dynamic_list_id,
            query=request.query,
            company_id=request.company_id,
            user_id=str(current_user.id),
            dbt_types=request.dbt_types
        )
        
        # バックグラウンドタスクは追加しない（Cloud Functionsが非同期実行）
        
        return {
            "session_id": result["session_id"],
            "status": "started",
            "message": "Preview execution started in background. Use session/{session_id}/status to check progress."
        }
        
    except Exception as e:
        logger.error(f"Failed to start background dbt preview: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to start background preview: {str(e)}"
        )


@router.get("/health")
async def health_check() -> Any:
    """
    dbt Preview API のヘルスチェック
    """
    try:
        # Cloud Functionsのヘルスチェックエンドポイントを呼び出し
        from app.plugin.dbt_preview_client import dbt_preview_client
        import aiohttp
        
        if not dbt_preview_client.base_url:
            return {"status": "error", "message": "DBT_PREVIEW_CLOUD_FUNCTION_URL not configured"}
        
        url = f"{dbt_preview_client.base_url}/health"
        
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    health_data = await response.json()
                    return {
                        "status": "healthy",
                        "cloud_function": health_data,
                        "admin_server": "healthy"
                    }
                else:
                    return {
                        "status": "error",
                        "message": f"Cloud Function health check failed: {response.status}"
                    }
                    
    except Exception as e:
        return {
            "status": "error",
            "message": f"Health check failed: {str(e)}"
        }