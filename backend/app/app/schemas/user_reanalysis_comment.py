from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


# Shared properties
class UserReanalysisCommentBase(BaseSchema):
    user_id: str
    sds_id: str
    comment: str


# Properties to receive via API on creation
class UserReanalysisCommentCreate(UserReanalysisCommentBase):
    pass


class UserInDB(BaseSchema):
    first_name: str
    last_name: str
    middle_name: str

    class Config:
        orm_mode = True


class UserReanalysisCommentInDB(UserReanalysisCommentBase):
    id: int
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None
    user: UserInDB

    class Config:
        orm_mode = True
