import asyncio
import time
import logging
from typing import Dict, Any

from app.plugin.cloud_function import cloud_function_client
from app.plugin.bigquery import bigquery_client
from app.plugin.preview_session import preview_session_manager
from app.core.config import settings

logger = logging.getLogger(__name__)


async def execute_temporary_preview(session_id: str, request_data: Dict[str, Any]):
    """
    Execute temporary preview in background
    
    Args:
        session_id: Preview session ID
        request_data: Dynamic list request data
    """
    start_time = time.time()
    
    try:
        logger.info(f"Starting background preview execution for session: {session_id}")
        
        # Update session status to processing
        preview_session_manager.update_session_results(
            session_id, {}, "processing", "Executing dbt transformation..."
        )
        
        # Check if Cloud Function URL is configured
        if not settings.DBT_PREVIEW_CLOUD_FUNCTION_URL:
            preview_session_manager.update_session_results(
                session_id, {}, "error", 
                "DBT_PREVIEW_CLOUD_FUNCTION_URL is not configured in environment variables",
                time.time() - start_time
            )
            return
        
        # Trigger Cloud Function for dbt execution using new dbt_preview_client
        try:
            from app.plugin.dbt_preview_client import dbt_preview_client
            
            # Use the new dbt preview client
            cloud_result = await dbt_preview_client.trigger_preview_session(
                dynamic_list_id=session_id,  # Use session_id directly
                query=request_data["query"],
                company_id=request_data.get("company_id"),
                user_id=request_data.get("user_id", "system"),
                dbt_types=request_data.get("dbt_types", ["int_dynamic_list_result_preview"])
            )
            logger.info(f"New dbt preview execution completed for session {session_id}: {cloud_result}")
            
        except Exception as e:
            logger.error(f"dbt preview execution failed for session {session_id}: {e}")
            # Fallback to old cloud function client
            try:
                cloud_result = await cloud_function_client.trigger_dbt_execution(
                    dynamic_list_id=session_id,
                    query=request_data["query"],
                    dbt_types=request_data.get("dbt_types", [])
                )
                logger.info(f"Fallback Cloud Function execution completed for session {session_id}: {cloud_result}")
            except Exception as fallback_error:
                logger.error(f"Both new and fallback execution failed for session {session_id}: {fallback_error}")
                preview_session_manager.update_session_results(
                    session_id, {}, "error", f"dbt execution failed: {str(e)}", 
                    time.time() - start_time
                )
                return
        
        # Update session status
        preview_session_manager.update_session_results(
            session_id, {}, "processing", "Reading results from BigQuery..."
        )
        
        # Read results from BigQuery
        try:
            # Query using preview_session_id for temporary previews from new Cloud Function
            preview_data = bigquery_client.query_table(
                dataset_id=settings.BIGQUERY_DESTINATION_DATASET_ID,
                table_id="int_dynamic_list_result_preview",  # 新しいプレビューテーブル
                limit=100,
                where_conditions=f"preview_session_id = '{session_id}'"
            )
            
            # If no results with preview_session_id, try legacy table
            if not preview_data:
                preview_data = bigquery_client.query_table(
                    dataset_id=settings.BIGQUERY_DESTINATION_DATASET_ID,
                    table_id=settings.BIGQUERY_DESTINATION_TABLE,
                    limit=100,
                    where_conditions=f"session_id = '{session_id}' OR dynamic_list_id = '{session_id}'"
                )
            
            total_rows = len(preview_data)
            logger.info(f"Retrieved {total_rows} preview rows from BigQuery for session {session_id}")
            
            # Update session with results
            is_local_dev = not settings.DBT_CLOUD_FUNCTION_URL
            results = {
                "total_rows": total_rows,
                "preview_data": preview_data,
                "dynamic_list_config": {
                    "name": request_data["name"],
                    "description": request_data.get("description", ""),
                    "query": request_data["query"],
                    "law_ids": request_data.get("law_ids", []),
                    "regulation_ids": request_data.get("regulation_ids", []),
                    "dbt_types": request_data.get("dbt_types", [])
                },
                "execution_mode": "local_development" if is_local_dev else "production",
                "cloud_function_used": not is_local_dev,
                "bigquery_used": not is_local_dev,
                "mock_data": is_local_dev
            }
            
            preview_session_manager.update_session_results(
                session_id, results, "completed", 
                f"Preview generated successfully with {total_rows} rows",
                time.time() - start_time
            )
            
        except Exception as e:
            logger.error(f"BigQuery read failed for session {session_id}: {e}")
            preview_session_manager.update_session_results(
                session_id, {}, "error", f"Failed to read preview results: {str(e)}",
                time.time() - start_time
            )
    
    except Exception as e:
        logger.error(f"Unexpected error in background preview execution for session {session_id}: {e}")
        preview_session_manager.update_session_results(
            session_id, {}, "error", f"Unexpected error: {str(e)}",
            time.time() - start_time
        )


def execute_temporary_preview_sync(session_id: str, request_data: Dict[str, Any]):
    """Synchronous wrapper for background task execution"""
    try:
        # Create new event loop for this thread if needed
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(execute_temporary_preview(session_id, request_data))
    except Exception as e:
        logger.error(f"Error in sync preview execution: {e}")
        preview_session_manager.update_session_results(
            session_id, {}, "error", f"Execution error: {str(e)}"
        )
    finally:
        try:
            loop.close()
        except:
            pass