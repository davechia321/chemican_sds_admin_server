from datetime import datetime
from typing import List, Optional

from app.schemas import BaseSchema


class CompanyFeatureSwitchScheduleResponse(BaseSchema):
    id: int
    company_id: str
    next_active_feature_ids: List[str] = []
    scheduled_at: datetime
    completed_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class CompanyFeatureSwitchScheduleCreate(BaseSchema):
    company_id: str
    # カンマ区切り文字列
    next_active_feature_ids: str
    scheduled_at: datetime


class CompanyFeatureSwitchScheduleUpdate(BaseSchema):
    completed_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class CompanyFeatureSwitchSchedulePatch(BaseSchema):
    id: int
    company_id: str
    company_name: str
    current_features: List[str] = []
    next_features: List[str] = []
