from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


# Shared properties
class AssistantLogSection8Base(BaseSchema):
    id: int
    user_id: str
    sds_id: str
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class AssistantLogSection8Create(AssistantLogSection8Base):
    id: Optional[int] = None
    pass


# Properties to receive via API on updatetime
class AssistantLogSection8Update(AssistantLogSection8Base):
    id: Optional[int] = None
    pass
