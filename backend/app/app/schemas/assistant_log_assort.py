from datetime import datetime
from typing import Optional

from app.schemas.admin_user import AdminUserResponse
from app.schemas.base import BaseSchema


# Shared properties
class AssistantLogAssortBase(BaseSchema):
    id: int
    user_id: str
    sds_id: str
    comment: str


# Shared properties
class AssistantLogAssortResponse(AssistantLogAssortBase):
    created_at: datetime
    updated_at: datetime
    user: AdminUserResponse
    pass


# Properties to receive via API on creation
class AssistantLogAssortCreate(AssistantLogAssortBase):
    id: Optional[int] = None
    pass
