from typing import Any, Dict, Optional, List
from pydantic import BaseModel


class PreviewDynamicListResult(BaseModel):
    """Model for dynamic list preview results"""
    
    dynamic_list_id: int
    status: str  # "success", "processing", "error"
    message: str
    total_rows: int = 0
    preview_data: list[Dict[str, Any]] = []
    execution_time: float = 0.0
    
    class Config:
        from_attributes = True


class DynamicListPreviewRequest(BaseModel):
    """Request model for temporary dynamic list preview"""
    
    name: str
    description: Optional[str] = None
    query: str
    law_ids: Optional[List[int]] = []
    regulation_ids: Optional[List[int]] = []
    dbt_types: Optional[List[str]] = []
    company_id: str
    
    class Config:
        from_attributes = True


class PreviewSessionResponse(BaseModel):
    """Response model for preview session creation"""
    
    preview_session_id: str
    
    class Config:
        from_attributes = True