from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


# Shared properties
class AssistantLogCrossCheckBase(BaseSchema):
    id: int
    user_id: str
    sds_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


# Shared properties
class AssistantLogCrossCheckResponse(BaseSchema):
    id: int
    user_id: str
    sds_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class AssistantLogCrossCheckCreate(AssistantLogCrossCheckBase):
    id: Optional[int] = None
    user_id: str
    sds_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on updatetime
class AssistantLogCrossCheckUpdate(AssistantLogCrossCheckBase):
    id: Optional[int] = None
    user_id: str
    sds_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
