import json
import logging
from typing import List, Dict, Any, Optional
from app.core.config import settings

# Lazy import to handle missing dependencies gracefully
bigquery = None
service_account = None

def _import_dependencies():
    global bigquery, service_account
    if bigquery is None:
        try:
            from google.cloud import bigquery
            from google.oauth2 import service_account
        except ImportError as e:
            logger.error(f"Missing BigQuery dependencies: {e}")
            raise ImportError(
                "google-cloud-bigquery is required. Install with: pip install google-cloud-bigquery"
            )

logger = logging.getLogger(__name__)


class BigQueryClient:
    """BigQuery client for data operations"""
    
    def __init__(self):
        self.client = None
        self._initialized = False
    
    def _ensure_initialized(self):
        """Ensure BigQuery client is initialized"""
        if not self._initialized:
            try:
                _import_dependencies()
                # Parse service account JSON from environment variable
                service_account_info = json.loads(settings.GOOGLE_CLOUD_BIGQUERY_SERVICE_ACCOUNT)
                credentials = service_account.Credentials.from_service_account_info(service_account_info)
                self.client = bigquery.Client(credentials=credentials, project=service_account_info["project_id"])
                self._initialized = True
                logger.info("BigQuery client initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize BigQuery client: {e}")
                raise
    
    def query_table(
        self, 
        dataset_id: str, 
        table_id: str, 
        limit: Optional[int] = 1000,
        where_conditions: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Query data from BigQuery table
        
        Args:
            dataset_id: BigQuery dataset ID
            table_id: BigQuery table ID  
            limit: Maximum number of rows to return
            where_conditions: Optional WHERE clause conditions
            
        Returns:
            List of dictionaries representing table rows
        """
        try:
            self._ensure_initialized()
            project_id = settings.BIGQUERY_NODE
            
            # Build query
            query = f"""
                SELECT *
                FROM `{project_id}.{dataset_id}.{table_id}`
            """
            
            if where_conditions:
                query += f" WHERE {where_conditions}"
            
            if limit:
                query += f" LIMIT {limit}"
            
            logger.info(f"Executing BigQuery query: {query}")
            
            # Execute query
            query_job = self.client.query(query)
            results = query_job.result()
            
            # Convert to list of dictionaries
            rows = []
            for row in results:
                rows.append(dict(row))
            
            logger.info(f"Query returned {len(rows)} rows")
            return rows
            
        except Exception as e:
            logger.error(f"BigQuery query failed: {e}")
            raise
    
    def get_preview_results(self, dynamic_list_id: int) -> List[Dict[str, Any]]:
        """
        Get preview results for a specific dynamic list
        
        Args:
            dynamic_list_id: ID of the dynamic list
            
        Returns:
            List of preview result rows
        """
        where_condition = f"dynamic_list_id = {dynamic_list_id}"
        
        return self.query_table(
            dataset_id=settings.BIGQUERY_DESTINATION_DATASET_ID,
            table_id=settings.BIGQUERY_DESTINATION_TABLE,
            limit=100,  # Limit preview to 100 rows
            where_conditions=where_condition
        )
    
    def check_table_exists(self, dataset_id: str, table_id: str) -> bool:
        """
        Check if a BigQuery table exists
        
        Args:
            dataset_id: BigQuery dataset ID
            table_id: BigQuery table ID
            
        Returns:
            True if table exists, False otherwise
        """
        try:
            self._ensure_initialized()
            project_id = settings.BIGQUERY_NODE
            table_ref = self.client.dataset(dataset_id).table(table_id)
            self.client.get_table(table_ref)
            return True
        except Exception:
            return False


# Global instance
bigquery_client = BigQueryClient()