from typing import Optional

from app.schemas.base import BaseSchema
from app.schemas.admin_user import AdminUserResponse


# Shared properties
class AssistantLogCrossCheckCommentBase(BaseSchema):
    id: int
    user_id: str
    sds_id: str
    assistant_log_cross_check_id: int
    comment: str


# Properties to receive via API on creation
class AssistantLogCrossCheckCommentResponse(AssistantLogCrossCheckCommentBase):
    id: int
    user_id: str
    sds_id: str
    assistant_log_cross_check_id: int
    comment: str
    user: AdminUserResponse


# Properties to receive via API on creation
class AssistantLogCrossCheckCommentCreate(AssistantLogCrossCheckCommentBase):
    id: Optional[int] = None
    user_id: str
    sds_id: str
    assistant_log_cross_check_id: int
    comment: str
