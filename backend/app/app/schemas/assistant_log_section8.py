from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class AssistantLogSection8Base(BaseModel):
    id: int
    user_id: str
    sds_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class AssistantLogSection8Create(AssistantLogSection8Base):
    id: Optional[int]
    user_id: str
    sds_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on updatetime
class AssistantLogSection8Update(AssistantLogSection8Base):
    id: Optional[int]
    user_id: str
    sds_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
