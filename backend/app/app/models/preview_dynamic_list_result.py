from typing import Any, Dict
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