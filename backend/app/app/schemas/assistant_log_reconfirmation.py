from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema
from app.schemas.admin_user import AdminUserResponse


class AssistantLogReconfirmationBase(BaseSchema):
    id: int
    user_id: str
    sds_id: str
    comment: str
    deleted_at: Optional[datetime] = None


class AssistantLogReconfirmation(AssistantLogReconfirmationBase):
    pass


class UpdateAssistantLogReconfirmationRequest(BaseSchema):
    sds_id: str
    comment: str


class UpdateAssistantLogReconfirmationResponse(BaseSchema):
    data: str


class GetAssistantLogReconfirmationResponse(AssistantLogReconfirmationBase):
    created_at: datetime
    updated_at: datetime
    user: AdminUserResponse


class AssistantLogReconfirmationCreate(AssistantLogReconfirmationBase):
    id: Optional[int] = None


class AssistantLogReconfirmationInDBBase(AssistantLogReconfirmationBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


class AssistantLogReconfirmation(AssistantLogReconfirmationInDBBase):
    pass
