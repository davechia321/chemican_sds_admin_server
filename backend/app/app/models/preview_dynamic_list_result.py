from typing import Any, Dict, Optional, List
from pydantic import BaseModel


class PreviewDynamicListResult(BaseModel):
    """Model for dynamic list preview results"""
    
    dynamic_list_id: int
    status: str  # "success", "processing", "error", "NO_DATA"
    message: str
    total_rows: int = 0
    preview_data: list[Dict[str, Any]] = []
    execution_time: float = 0.0
    
    # Frontend compatibility fields
    preview_session_id: Optional[str] = None
    total_count: Optional[int] = None
    limited_count: Optional[int] = None
    results: Optional[list[Dict[str, Any]]] = None
    
    class Config:
        from_attributes = True
        
    @property
    def frontend_compatible_data(self) -> Dict[str, Any]:
        """Return data in frontend-compatible format"""
        return {
            "dynamic_list_id": self.dynamic_list_id,
            "status": "NO_DATA" if (self.total_rows == 0 and self.status == "success") else self.status,
            "message": self.message,
            "execution_time": self.execution_time,
            # Frontend expected fields
            "preview_session_id": self.preview_session_id,
            "total_count": self.total_rows,
            "limited_count": len(self.preview_data),
            "results": self.preview_data,
            # Legacy fields for backward compatibility
            "total_rows": self.total_rows,
            "preview_data": self.preview_data
        }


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