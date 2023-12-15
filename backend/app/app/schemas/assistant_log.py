from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


# Shared properties
class AssistantLogBase(BaseSchema):
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


# Shared properties
class AssistantLogResponse(AssistantLogBase):
    id: int
    user_id: str
    sds_id: str
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class AssistantLogCreate(AssistantLogBase):
    id: Optional[int] = None
    user_id: str
    sds_id: str
    pass


# Properties to receive via API on updatetime
class AssistantLogUpdate(AssistantLogBase):
    id: int
    pass
