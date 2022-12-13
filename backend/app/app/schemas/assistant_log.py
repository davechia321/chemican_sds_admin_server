from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class AssistantLogBase(BaseModel):
    id: int
    user_id: str
    file_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class AssistantLogCreate(AssistantLogBase):
    id: Optional[int]
    user_id: str
    file_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on updatetime
class AssistantLogUpdate(AssistantLogBase):
    id: Optional[int]
    user_id: str
    file_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
