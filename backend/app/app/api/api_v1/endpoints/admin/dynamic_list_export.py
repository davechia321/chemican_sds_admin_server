import time
import logging
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from fastapi.responses import Response
from sqlalchemy.orm import Session
import urllib.parse

from app.api import deps
from app import crud
from app.core.config import settings
from app.models.preview_dynamic_list_result import (
    PreviewDynamicListResult, 
    DynamicListPreviewRequest, 
    PreviewSessionResponse
)
from app.plugin.preview_session import preview_session_manager
from app.plugin.preview_executor import execute_temporary_preview_sync
from app.plugin.csv_export import export_to_csv

router = APIRouter()
logger = logging.getLogger(__name__)






@router.post("/preview-temporary")
def create_temporary_preview(
    *,
    request: DynamicListPreviewRequest,
    background_tasks: BackgroundTasks,
    current_user: Any = Depends(deps.is_manager_and_more),
) -> PreviewSessionResponse:
    """
    Create a temporary preview session for a dynamic list without saving it.
    
    This endpoint creates a preview session and starts background processing
    to execute dbt transformations and generate preview results.
    """
    try:
        # Convert request to dict for storage
        request_data = request.dict()
        
        # Create preview session
        session_id = preview_session_manager.create_session(request_data)
        
        # Start background task to execute preview
        background_tasks.add_task(execute_temporary_preview_sync, session_id, request_data)
        
        logger.info(f"Created temporary preview session: {session_id}")
        
        return PreviewSessionResponse(preview_session_id=session_id)
        
    except Exception as e:
        logger.error(f"Error creating temporary preview: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to create preview session: {str(e)}")


@router.get("/preview/{session_id}/results")
def get_preview_results(
    *,
    session_id: str,
    limit: int = 100,
    current_user: Any = Depends(deps.is_manager_and_more),
) -> dict:
    """
    Get preview results for a temporary session.
    
    Args:
        session_id: Preview session ID
        limit: Maximum number of preview rows to return (default: 100)
    
    Returns the current status and results of the preview session.
    """
    try:
        session = preview_session_manager.get_session(session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Preview session not found or expired")
        
        response = {
            "session_id": session_id,
            "status": session.status,
            "message": session.message,
            "execution_time": session.execution_time,
            "created_at": session.created_at.isoformat(),
            "expires_at": session.expires_at.isoformat(),
        }
        
        if session.results:
            preview_data = session.results.get("preview_data", [])
            # Apply limit to preview data
            limited_preview_data = preview_data[:limit] if len(preview_data) > limit else preview_data
            total_count = session.results.get("total_rows", 0)
            
            # Update response to match frontend expectations
            response.update({
                "preview_session_id": session_id,  # Add session ID for frontend
                "total_count": total_count,  # Frontend expects total_count
                "limited_count": len(limited_preview_data),  # Frontend expects limited_count
                "results": limited_preview_data,  # Frontend expects results array
                "dynamic_list_config": session.results.get("dynamic_list_config", {}),
                "execution_mode": session.results.get("execution_mode", "production"),
                "limit_applied": limit,
                # Keep legacy fields for backward compatibility
                "total_rows": total_count,
                "returned_rows": len(limited_preview_data),
                "preview_data": limited_preview_data
            })
            
            # Handle zero results case
            if total_count == 0:
                response["status"] = "NO_DATA" if session.status == "completed" else session.status
        else:
            # No results yet - still processing or error
            response.update({
                "preview_session_id": session_id,
                "total_count": 0,
                "limited_count": 0,
                "results": [],
                "limit_applied": limit
            })
        
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting preview results for session {session_id}: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to get preview results: {str(e)}")


@router.get("/preview/{session_id}/export-csv")
def export_preview_csv(
    *,
    session_id: str,
    current_user: Any = Depends(deps.is_manager_and_more),
) -> Response:
    """
    Export preview results as CSV file.
    
    Downloads the preview results in CSV format.
    """
    try:
        session = preview_session_manager.get_session(session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Preview session not found or expired")
        
        if session.status != "completed" or not session.results:
            raise HTTPException(status_code=400, detail="Preview results not ready for export")
        
        preview_data = session.results.get("preview_data", [])
        total_rows = session.results.get("total_rows", 0)
        
        if not preview_data or total_rows == 0:
            # Return empty CSV with headers for zero results
            csv_content = "No data found matching the specified criteria.\n"
            config = session.results.get("dynamic_list_config", {})
            list_name = config.get("name", "preview")
            safe_name = "".join(c for c in list_name if c.isalnum() or c in (' ', '-', '_')).rstrip()
            filename = f"{safe_name}_preview_empty.csv"
            
            logger.info(f"Exporting empty CSV for session {session_id}: {filename}")
            
            # Encode filename for HTTP header
            encoded_filename = urllib.parse.quote(filename, safe='')
            
            return Response(
                content=csv_content,
                media_type="text/csv",
                headers={"Content-Disposition": f"attachment; filename*=UTF-8''{encoded_filename}"}
            )
        
        # Generate CSV content
        csv_content = export_to_csv(preview_data)
        
        # Get dynamic list name for filename
        config = session.results.get("dynamic_list_config", {})
        list_name = config.get("name", "preview")
        # Sanitize filename
        safe_name = "".join(c for c in list_name if c.isalnum() or c in (' ', '-', '_')).rstrip()
        filename = f"{safe_name}_preview.csv"
        
        logger.info(f"Exporting CSV for session {session_id}: {filename}")
        
        # Encode filename for HTTP header
        encoded_filename = urllib.parse.quote(filename, safe='')
        
        return Response(
            content=csv_content,
            media_type="text/csv; charset=utf-8",
            headers={"Content-Disposition": f"attachment; filename*=UTF-8''{encoded_filename}"}
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error exporting CSV for session {session_id}: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to export CSV: {str(e)}")