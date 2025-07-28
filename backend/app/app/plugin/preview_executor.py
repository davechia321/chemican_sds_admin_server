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
        if not settings.DBT_CLOUD_FUNCTION_URL:
            logger.info("DBT_CLOUD_FUNCTION_URL not configured, using local mock for development")
            # Simulate Cloud Function call delay
            await asyncio.sleep(2)
            
            # Mock Cloud Function response
            cloud_result = {
                "status": "success",
                "message": "Mock dbt execution completed",
                "session_id": session_id,
                "processing_time": 2.1,
                "rows_processed": 150
            }
            logger.info(f"Mock Cloud Function execution completed for session {session_id}")
        else:
            # Real Cloud Function call for production
            try:
                # Use session_id directly as the identifier for BigQuery
                cloud_result = await cloud_function_client.trigger_dbt_execution(
                    dynamic_list_id=session_id,  # Use session_id directly
                    query=request_data["query"],
                    dbt_types=request_data.get("dbt_types", [])
                )
                logger.info(f"Cloud Function execution completed for session {session_id}: {cloud_result}")
                
            except Exception as e:
                logger.error(f"Cloud Function execution failed for session {session_id}: {e}")
                preview_session_manager.update_session_results(
                    session_id, {}, "error", f"dbt execution failed: {str(e)}", 
                    time.time() - start_time
                )
                return
        
        # Update session status
        preview_session_manager.update_session_results(
            session_id, {}, "processing", "Reading results from BigQuery..."
        )
        
        # Read results from BigQuery (or use mock data for local development)
        try:
            if not settings.DBT_CLOUD_FUNCTION_URL:
                # Use hardcoded mock data for local development
                logger.info("Using hardcoded mock data for local development")
                
                # Generate realistic chemical data for local development
                companies = ["東京化学株式会社", "大阪ケミカル工業", "名古屋サイエンス", "福岡バイオテック", "仙台マテリアル"]
                chemicals = ["トルエン", "ベンゼン", "アセトン", "エタノール", "メタノール", "キシレン", "フェノール", "エチレン"]
                regulations = ["PRTR法", "化審法", "安衛法", "毒劇法", "化管法"]
                
                preview_data = [
                    {
                        "id": i + 1,
                        "session_id": session_id,
                        "company_name": companies[i % len(companies)],
                        "chemical_name": f"{chemicals[i % len(chemicals)]}_{i+1}",
                        "cas_number": f"{100+i:03d}-{10+i:02d}-{i%10}",
                        "regulation_type": regulations[i % len(regulations)],
                        "law_category": f"分類{(i % 5) + 1}",
                        "risk_level": ["低", "中", "高"][i % 3],
                        "amount_kg": (i + 1) * 100,
                        "last_updated": f"2024-{((i % 12) + 1):02d}-{((i % 28) + 1):02d}",
                        "molecular_formula": f"C{(i % 10) + 1}H{((i % 10) + 1) * 2}O{(i % 3) + 1}",
                        "melting_point_celsius": 100 + (i * 5),
                        "boiling_point_celsius": 200 + (i * 10),
                        "density_g_ml": round(0.8 + (i * 0.01), 2),
                        "ph_value": round(7.0 + ((i % 6) - 3) * 0.5, 1),
                        "solubility": "可溶" if i % 2 == 0 else "難溶",
                        "storage_condition": "冷暗所保存" if i % 3 == 0 else "常温保存",
                        "supplier": f"サプライヤー{(i % 10) + 1}",
                        "batch_number": f"BATCH-{2024}-{(i + 1):04d}",
                        "query_matched": True,
                        "processing_timestamp": f"2024-07-24T{((i % 24)):02d}:00:00Z"
                    }
                    for i in range(25)  # Generate 25 mock records
                ]
                
                total_rows = len(preview_data)
                logger.info(f"Generated {total_rows} mock preview rows for session {session_id}")
                
            else:
                # Real BigQuery query for production
                # Query using session_id for temporary previews
                preview_data = bigquery_client.query_table(
                    dataset_id=settings.BIGQUERY_DESTINATION_DATASET_ID,
                    table_id=settings.BIGQUERY_DESTINATION_TABLE,
                    limit=100,
                    where_conditions=f"session_id = '{session_id}'"
                )
                
                # If no results with session_id, try using dynamic_list_id column
                if not preview_data:
                    preview_data = bigquery_client.query_table(
                        dataset_id=settings.BIGQUERY_DESTINATION_DATASET_ID,
                        table_id=settings.BIGQUERY_DESTINATION_TABLE,
                        limit=100,
                        where_conditions=f"dynamic_list_id = '{session_id}'"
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