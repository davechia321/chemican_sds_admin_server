from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class AssistantLogAssortBase(BaseModel):
    id: int
    user_id: str
    sds_id: str
    comment: str


# Properties to receive via API on creation
class AssistantLogAssortCreate(AssistantLogAssortBase):
    id: Optional[int]
    user_id: str
    sds_id: str
    comment: str


class UserInDB(BaseModel):
    first_name: str
    last_name: str
    middle_name: str

    class Config:
        orm_mode = True


class AssistantLogAssortInDB(AssistantLogAssortBase):
    id: int
    created_at: datetime
    user_id: str
    sds_id: str
    comment: str
    user: UserInDB

    class Config:
        orm_mode = True
