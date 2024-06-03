from datetime import datetime
from typing import Optional

from app.schemas.user import UserResponse
from app.schemas.base import BaseSchema


class AssistantLogReconfirmationBase(BaseSchema):
    id: int
    user_id: str
    sds_id: str
    comment: str
    deleted_at: Optional[datetime] = None


class AssistantLogReconfirmation(AssistantLogReconfirmationBase):
    pass


class AssistantLogReconfirmationRequest():
    user_id: str
    sds_id: str
    comment: str

class AssistantLogReconfirmationResponse():
    pass


class AssistantLogReconfirmationCreate(AssistantLogReconfirmationBase):
    id: Optional[int] = None


class AssistantLogReconfirmationInDBBase(AssistantLogReconfirmationBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


class AssistantLogReconfirmation(AssistantLogReconfirmationInDBBase):
    pass
