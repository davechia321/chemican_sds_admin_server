from datetime import datetime
from typing import Optional

from app.schemas.user import UserResponse
from app.schemas.base import BaseSchema


# Shared properties
class AssistantLogCannotAnalysisBase(BaseSchema):
    id: int
    user_id: str
    sds_id: str
    comment: str
    pass


# Shared properties
class AssistantLogCannotAnalysisResponse(AssistantLogCannotAnalysisBase):
    created_at: datetime
    updated_at: datetime
    user: UserResponse
    pass


# Properties to receive via API on creation
class AssistantLogCannotAnalysisCreate(AssistantLogCannotAnalysisBase):
    id: Optional[int] = None
    pass
