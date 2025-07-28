"""
dbt Preview Cloud Function API クライアント
"""
import asyncio
import logging
from typing import Dict, Any, Optional, List
import aiohttp
from app.core.config import settings

logger = logging.getLogger(__name__)


class DbtPreviewFunctionClient:
    """dbt Preview Cloud Function APIクライアント"""
    
    def __init__(self):
        self.base_url = settings.DBT_PREVIEW_CLOUD_FUNCTION_URL
        self.timeout = aiohttp.ClientTimeout(total=300)  # 5分タイムアウト
        
    async def trigger_preview_session(
        self, 
        dynamic_list_id: str,
        query: str,
        company_id: Optional[str] = None,
        user_id: Optional[str] = None,
        dbt_types: Optional[List[str]] = None,
        law_ids: Optional[List[str]] = None,
        regulation_ids: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """プレビューセッションを作成・実行
        
        Args:
            dynamic_list_id: Dynamic List ID
            query: 実行するクエリ
            company_id: 会社ID
            user_id: ユーザーID 
            dbt_types: dbtモデルタイプのリスト
            
        Returns:
            Dict[str, Any]: セッション作成結果
            
        Raises:
            Exception: API呼び出しエラー
        """
        if not self.base_url:
            raise ValueError("DBT_PREVIEW_CLOUD_FUNCTION_URL is not configured")
        
        url = f"{self.base_url}/preview-temporary"
        
        payload = {
            "dynamic_list_id": dynamic_list_id,
            "query": query,
            "dbt_types": dbt_types or [],
            "destination_dataset": settings.BIGQUERY_DESTINATION_DATASET_ID,
            "destination_table": "int_dynamic_list_result_preview",
            "company_id": company_id,
            "user_id": user_id
        }
        
        # Add optional parameters if provided
        if law_ids:
            payload["law_ids"] = law_ids
        if regulation_ids:
            payload["regulation_ids"] = regulation_ids
        
        logger.info(f"Triggering dbt preview session for dynamic_list_id: {dynamic_list_id}")
        
        async with aiohttp.ClientSession(timeout=self.timeout) as session:
            try:
                async with session.post(url, json=payload) as response:
                    response_data = await response.json()
                    
                    if response.status == 201:
                        logger.info(f"Preview session created successfully: {response_data.get('session_id')}")
                        return response_data
                    else:
                        error_msg = response_data.get('error', 'Unknown error')
                        logger.error(f"Failed to create preview session: {error_msg}")
                        raise Exception(f"Cloud Function API error: {error_msg}")
                        
            except aiohttp.ClientError as e:
                logger.error(f"HTTP client error: {str(e)}")
                raise Exception(f"Failed to connect to Cloud Function: {str(e)}")
            except Exception as e:
                logger.error(f"Unexpected error: {str(e)}")
                raise
    
    async def get_session_status(self, session_id: str) -> Dict[str, Any]:
        """セッションのステータスを取得
        
        Args:
            session_id: セッションID
            
        Returns:
            Dict[str, Any]: セッション状態情報
        """
        if not self.base_url:
            raise ValueError("DBT_PREVIEW_CLOUD_FUNCTION_URL is not configured")
        
        url = f"{self.base_url}/preview/{session_id}/status"
        
        async with aiohttp.ClientSession(timeout=self.timeout) as session:
            try:
                async with session.get(url) as response:
                    response_data = await response.json()
                    
                    if response.status == 200:
                        return response_data
                    else:
                        error_msg = response_data.get('error', 'Unknown error')
                        raise Exception(f"Failed to get session status: {error_msg}")
                        
            except aiohttp.ClientError as e:
                logger.error(f"HTTP client error: {str(e)}")
                raise Exception(f"Failed to connect to Cloud Function: {str(e)}")
    
    async def get_session_results(
        self, 
        session_id: str, 
        format: str = "json",
        limit: int = 1000
    ) -> Dict[str, Any]:
        """セッション結果を取得
        
        Args:
            session_id: セッションID
            format: 結果フォーマット ("json" または "csv")
            limit: 取得件数制限
            
        Returns:
            Dict[str, Any]: セッション結果データ
        """
        if not self.base_url:
            raise ValueError("DBT_PREVIEW_CLOUD_FUNCTION_URL is not configured")
        
        url = f"{self.base_url}/preview/{session_id}/results"
        params = {
            "format": format,
            "limit": limit
        }
        
        async with aiohttp.ClientSession(timeout=self.timeout) as session:
            try:
                async with session.get(url, params=params) as response:
                    if format == "csv":
                        # CSV形式の場合はテキストとして取得
                        csv_content = await response.text()
                        return {
                            "session_id": session_id,
                            "format": "csv",
                            "content": csv_content,
                            "filename": response.headers.get('Content-Disposition', '').split('filename=')[-1].strip('"')
                        }
                    else:
                        # JSON形式の場合
                        response_data = await response.json()
                        
                        if response.status == 200:
                            return response_data
                        elif response.status == 202:
                            # まだ実行中
                            return {
                                "session_id": session_id,
                                "status": "running",
                                "message": "Session is still running"
                            }
                        else:
                            error_msg = response_data.get('error', 'Unknown error')
                            raise Exception(f"Failed to get session results: {error_msg}")
                            
            except aiohttp.ClientError as e:
                logger.error(f"HTTP client error: {str(e)}")
                raise Exception(f"Failed to connect to Cloud Function: {str(e)}")
    
    async def wait_for_completion(
        self, 
        session_id: str, 
        max_wait_time: int = 300,
        poll_interval: int = 5
    ) -> Dict[str, Any]:
        """セッション完了まで待機
        
        Args:
            session_id: セッションID
            max_wait_time: 最大待機時間（秒）
            poll_interval: ポーリング間隔（秒）
            
        Returns:
            Dict[str, Any]: 最終的なセッション状態
        """
        start_time = asyncio.get_event_loop().time()
        
        while True:
            status_data = await self.get_session_status(session_id)
            session_status = status_data.get('status')
            
            if session_status in ['completed', 'failed']:
                logger.info(f"Session {session_id} finished with status: {session_status}")
                return status_data
            
            # タイムアウトチェック
            elapsed_time = asyncio.get_event_loop().time() - start_time
            if elapsed_time > max_wait_time:
                logger.warning(f"Session {session_id} timed out after {max_wait_time} seconds")
                raise Exception(f"Session timeout after {max_wait_time} seconds")
            
            # 次のポーリングまで待機
            await asyncio.sleep(poll_interval)
    
    async def execute_and_wait(
        self,
        dynamic_list_id: str,
        query: str,
        company_id: Optional[str] = None,
        user_id: Optional[str] = None,
        dbt_types: Optional[List[str]] = None,
        law_ids: Optional[List[str]] = None,
        regulation_ids: Optional[List[str]] = None,
        max_wait_time: int = 300
    ) -> Dict[str, Any]:
        """プレビューを実行して完了まで待機
        
        Args:
            dynamic_list_id: Dynamic List ID
            query: 実行するクエリ
            company_id: 会社ID
            user_id: ユーザーID
            dbt_types: dbtモデルタイプのリスト
            max_wait_time: 最大待機時間（秒）
            
        Returns:
            Dict[str, Any]: 実行結果
        """
        # セッションを作成
        create_result = await self.trigger_preview_session(
            dynamic_list_id=dynamic_list_id,
            query=query,
            company_id=company_id,
            user_id=user_id,
            dbt_types=dbt_types,
            law_ids=law_ids,
            regulation_ids=regulation_ids
        )
        
        session_id = create_result.get('session_id')
        if not session_id:
            raise Exception("Failed to get session_id from creation response")
        
        # 完了まで待機
        final_status = await self.wait_for_completion(
            session_id=session_id,
            max_wait_time=max_wait_time
        )
        
        if final_status.get('status') == 'completed':
            # 結果を取得
            results = await self.get_session_results(session_id)
            return {
                "session_id": session_id,
                "status": "completed",
                "results": results
            }
        else:
            # 失敗
            error_msg = final_status.get('error_message', 'Unknown error')
            raise Exception(f"Session failed: {error_msg}")


# シングルトンインスタンス
dbt_preview_client = DbtPreviewFunctionClient()