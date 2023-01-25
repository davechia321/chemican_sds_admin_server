from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class AssistantLogCrossCheckBase(BaseModel):
    id: int
    user_id: str
    sds_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class AssistantLogCrossCheckCreate(AssistantLogCrossCheckBase):
    id: Optional[int]
    user_id: str
    sds_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on updatetime
class AssistantLogCrossCheckUpdate(AssistantLogCrossCheckBase):
    id: Optional[int]
    user_id: str
    sds_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
