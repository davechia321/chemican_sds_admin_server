from datetime import datetime
from typing import Optional

from app.schemas.sds import SdsForUser
from pydantic import BaseModel


class DynamicListResultQuery(BaseModel):
    dynamic_list_id: int
    company_id: str
    query: str


# Shared properties
class DynamicListResult(BaseModel):
    dynamic_list_id: int
    sds_id: str
    company_id: str
    user_id: Optional[str] = None
    source: Optional[str] = None
    cause: Optional[str] = None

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