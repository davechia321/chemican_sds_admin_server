from datetime import datetime
from typing import Optional

from app.constant.enum import SourceTypeId
from app.schemas.sds import SdsForUser
from pydantic import BaseModel


class DynamicListResultQuery(BaseModel):
    dynamic_list_id: int
    company_id: str
    query: str


# Shared properties
class DynamicListResult(BaseModel):
    company_id: str
    sds_id: str
    dynamic_list_id: int
    user_id: Optional[str] = None
    source: Optional[int] = None
    cause: Optional[str] = None
    note: Optional[str] = None

# Properties to receive via API on creation
class DynamicListResultCreate(DynamicListResult):
    pass


# Properties to receive via API on update
class DynamicListResultUpdate(DynamicListResult):
    id: int
    deleted_at: Optional[datetime] = None


class DynamicListResultDelete(DynamicListResult):
    id: int
    deleted_at: datetime


class DynamicListResultInDBBase(DynamicListResult):
    id: int

    class Config:
        orm_mode = True


class DynamicListResultInDBBaseForUser(DynamicListResultInDBBase):
    updated_at: datetime
    sds:SdsForUser

    class Config:
        orm_mode = True