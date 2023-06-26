from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class AssistantLogCrossCheckCommentBase(BaseModel):
    id: int
    user_id: str
    sds_id: str
    assistant_log_cross_check_id: int
    comment: str


# Properties to receive via API on creation
class AssistantLogCrossCheckCommentCreate(AssistantLogCrossCheckCommentBase):
    id: Optional[int]
    user_id: str
    sds_id: str
    assistant_log_cross_check_id: int
    comment: str


class UserInDB(BaseModel):
    first_name: str
    last_name: str
    middle_name: str

    class Config:
        orm_mode = True


class AssistantLogCrossCheckCommentInDB(AssistantLogCrossCheckCommentBase):
    id: int
    created_at: datetime
    user_id: str
    sds_id: str
    assistant_log_cross_check_id: int
    comment: str
    user: UserInDB

    class Config:
        orm_mode = True
