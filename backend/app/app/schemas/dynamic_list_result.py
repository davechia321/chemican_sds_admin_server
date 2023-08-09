from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class DynamicListResultQuery(BaseModel):
    query: str


# Shared properties
class DynamicListResult(BaseModel):
    dynamic_list_id: int
    sds_id: str
    company_id: str


# Properties to receive via API on creation
class DynamicListResultCreate(DynamicListResult):
    pass


# Properties to receive via API on update
class DynamicListResultUpdate(DynamicListResult):
    id: int


class DynamicListResultDelete(DynamicListResult):
    id: int
    deleted_at: datetime


class DynamicListResultInDBBase(DynamicListResult):
    id: int

    class Config:
        orm_mode = True