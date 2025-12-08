from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema
from app.schemas.admin_user import AdminUserResponse


class AssistantLogReanalysisBase(BaseSchema):
    id: int
    user_id: str
    sds_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class AssistantLogReanalysis(AssistantLogReanalysisBase):
    pass


class AssistantLogReanalysisResponse(AssistantLogReanalysisBase):
    created_at: datetime
    updated_at: datetime
    user: Optional[AdminUserResponse] = None


class AssistantLogReanalysisCreate(AssistantLogReanalysisBase):
    id: Optional[int] = None


class AssistantLogReanalysisUpdate(BaseSchema):
    id: int
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class AssistantLogReanalysisInDBBase(AssistantLogReanalysisBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


class AssistantLogReanalysisInDB(AssistantLogReanalysisInDBBase):
    pass

