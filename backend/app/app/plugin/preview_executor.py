import asyncio
import time
import logging
from typing import Dict, Any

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
            
            # Prepare parameters for Cloud Function
            # Convert law_ids and regulation_ids to strings if they are integers
            law_ids = request_data.get("law_ids", [])
            if law_ids and isinstance(law_ids[0], int):
                law_ids = [str(id) for id in law_ids]
            
            regulation_ids = request_data.get("regulation_ids", [])
            if regulation_ids and isinstance(regulation_ids[0], int):
                regulation_ids = [str(id) for id in regulation_ids]
            
            # Use the new dbt preview client
            cloud_result = await dbt_preview_client.trigger_preview_session(
                dynamic_list_id = 0,  # プレビュー状態の場合は、idは存在しないので、「0」固定
                dynamic_list_name = "preview",  # プレビュー状態の場合は、nameは存在しないので、「preview」固定
                query=request_data["query"],
                company_id=request_data.get("company_id"),
                user_id=request_data.get("user_id", "system"),
                dbt_types=request_data.get("dbt_types", []),  # Empty array is valid, Cloud Function will use defaults
                law_ids=law_ids,
                regulation_ids=regulation_ids
            )
            
            # Extract the actual session_id from Cloud Function response
            cf_session_id = cloud_result.get('session_id', session_id)
            logger.info(f"New dbt preview session created with ID {cf_session_id} for local session {session_id}")
            
        except Exception as e:
            logger.error(f"dbt preview execution failed for session {session_id}: {e}")
            preview_session_manager.update_session_results(
                session_id, {}, "error", f"dbt execution failed: {str(e)}", 
                time.time() - start_time
            )
            return
        
        # Update session status
        preview_session_manager.update_session_results(
            session_id, {}, "processing", "Waiting for completion and reading results from Cloud Function..."
        )
        
        # Read results from Cloud Function instead of BigQuery directly
        try:
            from app.plugin.dbt_preview_client import dbt_preview_client
            
            # Use the Cloud Function's session_id if available
            cf_session_id = cloud_result.get('session_id', session_id) if 'cloud_result' in locals() else session_id
            
            # Wait for completion and get results from Cloud Function
            logger.info(f"Waiting for session completion and retrieving results from Cloud Function for session {cf_session_id}")
            final_status = await dbt_preview_client.wait_for_completion(
                session_id=cf_session_id,
                max_wait_time=300,  # 5 minutes max wait
                poll_interval=5     # Check every 5 seconds
            )
            
            if final_status.get('status') == 'completed':
                # Get results from Cloud Function
                cloud_results = await dbt_preview_client.get_session_results(
                    session_id=cf_session_id,  # Use Cloud Function's session ID
                    format="json",
                    limit=100
                )
                
                # Extract results based on Cloud Function response format
                preview_data = cloud_results.get('results', [])
                total_rows = cloud_results.get('count', len(preview_data))
                logger.info(f"Retrieved {total_rows} preview rows from Cloud Function for session {session_id}")
                
                # Update session with Cloud Function results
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
                    "execution_mode": "production",
                    "cloud_function_used": True,
                    "bigquery_used": True,
                    "mock_data": False
                }
                
                # Set appropriate message and status based on result count
                if total_rows == 0:
                    message = "プレビューが完了しましたが、条件に一致するデータが見つかりませんでした。"
                else:
                    message = f"プレビューが正常に完了しました。{total_rows}件のデータが見つかりました。"
                
                preview_session_manager.update_session_results(
                    session_id, results, "completed", message, time.time() - start_time
                )
                return  # Exit successfully
                
            else:
                # Session failed
                error_msg = final_status.get('error_message', 'Session execution failed')
                raise Exception(f"Cloud Function session failed: {error_msg}")
            
        except Exception as cf_error:
            logger.error(f"Cloud Function result retrieval failed for session {session_id}: {cf_error}")
            preview_session_manager.update_session_results(
                session_id, {}, "error", f"Failed to retrieve preview results: {str(cf_error)}", 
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