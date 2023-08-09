from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class DynamicList(BaseModel):
    name: str
    description: Optional[str] = None
    created_by: str
    query: str
    company_id: str


# Properties to receive via API on creation
class DynamicListCreate(DynamicList):
    pass


# Properties to receive via API on update
class DynamicListUpdate(DynamicList):
    id: int


class DynamicListDelete(DynamicList):
    id: int
    deleted_at: datetime


class DynamicListInDBBase(DynamicList):
    id: int

    class Config:
        orm_mode = True