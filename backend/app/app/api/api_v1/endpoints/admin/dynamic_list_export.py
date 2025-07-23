import time
import logging
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session

from app.api import deps
from app import crud
from app.core.config import settings
from app.models.preview_dynamic_list_result import PreviewDynamicListResult
from app.plugin.cloud_function import cloud_function_client
from app.plugin.bigquery import bigquery_client

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/{dynamic_list_id}/run-preview")
def run_preview(
    *,
    db: Session = Depends(deps.get_db),
    dynamic_list_id: int,
    current_user: Any = Depends(deps.is_manager_and_more),
) -> PreviewDynamicListResult:
    """
    Run preview for dynamic list export.
    
    This endpoint:
    1. Validates the dynamic list exists
    2. Triggers Cloud Function to execute dbt transformations
    3. Reads results from BigQuery
    4. Returns preview data
    """
    start_time = time.time()
    
    try:
        # Validate dynamic list exists
        dynamic_list = crud.dynamic_list.get(db=db, id=dynamic_list_id)
        if not dynamic_list:
            raise HTTPException(status_code=404, detail="Dynamic list not found")
        
        logger.info(f"Starting preview for dynamic_list_id: {dynamic_list_id}")
        
        # Check if query is ready
        if not dynamic_list.is_query_ready:
            return PreviewDynamicListResult(
                dynamic_list_id=dynamic_list_id,
                status="error",
                message="Dynamic list query is not ready",
                execution_time=time.time() - start_time
            )
        
        # Trigger Cloud Function for dbt execution
        try:
            cloud_result = cloud_function_client.trigger_dbt_execution_sync(
                dynamic_list_id=dynamic_list_id,
                query=dynamic_list.query,
                dbt_types=dynamic_list.dbt_types
            )
            logger.info(f"Cloud Function execution completed: {cloud_result}")
        except Exception as e:
            logger.error(f"Cloud Function execution failed: {e}")
            return PreviewDynamicListResult(
                dynamic_list_id=dynamic_list_id,
                status="error",
                message=f"dbt execution failed: {str(e)}",
                execution_time=time.time() - start_time
            )
        
        # Read results from BigQuery
        try:
            preview_data = bigquery_client.get_preview_results(dynamic_list_id)
            total_rows = len(preview_data)
            
            logger.info(f"Retrieved {total_rows} preview rows from BigQuery")
            
            return PreviewDynamicListResult(
                dynamic_list_id=dynamic_list_id,
                status="success",
                message=f"Preview generated successfully with {total_rows} rows",
                total_rows=total_rows,
                preview_data=preview_data,
                execution_time=time.time() - start_time
            )
            
        except Exception as e:
            logger.error(f"BigQuery read failed: {e}")
            return PreviewDynamicListResult(
                dynamic_list_id=dynamic_list_id,
                status="error",
                message=f"Failed to read preview results: {str(e)}",
                execution_time=time.time() - start_time
            )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error in run_preview: {e}")
        return PreviewDynamicListResult(
            dynamic_list_id=dynamic_list_id,
            status="error",
            message=f"Unexpected error: {str(e)}",
            execution_time=time.time() - start_time
        )


@router.get("/{dynamic_list_id}/preview-status")
def get_preview_status(
    *,
    db: Session = Depends(deps.get_db),
    dynamic_list_id: int,
    current_user: Any = Depends(deps.is_manager_and_more),
) -> dict:
    """
    Get the current status of preview generation for a dynamic list.
    """
    dynamic_list = crud.dynamic_list.get(db=db, id=dynamic_list_id)
    if not dynamic_list:
        raise HTTPException(status_code=404, detail="Dynamic list not found")
    
    # Check if results exist in BigQuery
    try:
        has_results = bigquery_client.check_table_exists(
            dataset_id=settings.BIGQUERY_DESTINATION_DATASET_ID,
            table_id=settings.BIGQUERY_DESTINATION_TABLE
        )
        
        if has_results:
            # Try to get a count of rows for this dynamic list
            preview_data = bigquery_client.get_preview_results(dynamic_list_id)
            row_count = len(preview_data)
        else:
            row_count = 0
        
        return {
            "dynamic_list_id": dynamic_list_id,
            "has_preview_results": has_results,
            "preview_row_count": row_count,
            "is_query_ready": dynamic_list.is_query_ready
        }
    except Exception as e:
        logger.error(f"Error checking preview status: {e}")
        return {
            "dynamic_list_id": dynamic_list_id,
            "has_preview_results": False,
            "preview_row_count": 0,
            "is_query_ready": dynamic_list.is_query_ready,
            "error": str(e)
        }