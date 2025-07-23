import asyncio
import aiohttp
import logging
from typing import Dict, Any, Optional
from app.core.config import settings

logger = logging.getLogger(__name__)


class CloudFunctionClient:
    """Client for calling Google Cloud Functions"""
    
    def __init__(self):
        self.timeout = aiohttp.ClientTimeout(total=300)  # 5 minutes timeout
    
    async def trigger_dbt_execution(
        self, 
        dynamic_list_id, 
        query: str,
        dbt_types: Optional[list] = None
    ) -> Dict[str, Any]:
        """
        Trigger Cloud Function to execute dbt transformation
        
        Args:
            dynamic_list_id: ID of the dynamic list
            query: SQL query to execute
            dbt_types: List of dbt types for transformation
            
        Returns:
            Response from Cloud Function
        """
        if not settings.DBT_CLOUD_FUNCTION_URL:
            raise ValueError("DBT_CLOUD_FUNCTION_URL is not configured")
        
        payload = {
            "dynamic_list_id": dynamic_list_id,
            "session_id": str(dynamic_list_id),  # For temporary previews, this will be the session_id
            "query": query,
            "dbt_types": dbt_types or [],
            "destination_dataset": settings.BIGQUERY_DESTINATION_DATASET_ID,
            "destination_table": settings.BIGQUERY_DESTINATION_TABLE
        }
        
        try:
            logger.info(f"Triggering dbt execution for dynamic_list_id: {dynamic_list_id}")
            
            async with aiohttp.ClientSession(timeout=self.timeout) as session:
                async with session.post(
                    settings.DBT_CLOUD_FUNCTION_URL,
                    json=payload,
                    headers={"Content-Type": "application/json"}
                ) as response:
                    
                    if response.status == 200:
                        result = await response.json()
                        logger.info(f"dbt execution successful: {result}")
                        return result
                    else:
                        error_text = await response.text()
                        logger.error(f"dbt execution failed: {response.status} - {error_text}")
                        raise Exception(f"Cloud Function call failed: {response.status} - {error_text}")
                        
        except asyncio.TimeoutError:
            logger.error("dbt execution timed out")
            raise Exception("dbt execution timed out")
        except Exception as e:
            logger.error(f"Error calling Cloud Function: {e}")
            raise
    
    def trigger_dbt_execution_sync(
        self, 
        dynamic_list_id, 
        query: str,
        dbt_types: Optional[list] = None
    ) -> Dict[str, Any]:
        """
        Synchronous wrapper for triggering dbt execution
        """
        return asyncio.run(
            self.trigger_dbt_execution(dynamic_list_id, query, dbt_types)
        )


# Global instance
cloud_function_client = CloudFunctionClient()