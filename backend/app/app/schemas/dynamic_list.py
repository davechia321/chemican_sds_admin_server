from datetime import datetime
from typing import Any, Dict, Optional

from pydantic import BaseModel, Json, validator


# Shared properties
class DynamicList(BaseModel):
    name: str
    description: Optional[str] = None
    created_by: str
    query: str
    highlight: Dict[str, Any] = {}
    company_id: str
    last_count: int = 0


# Properties to receive via API on creation
class DynamicListCreate(DynamicList):
    pass


# Properties to receive via API on update
class DynamicListUpdate(DynamicList):
    id: int


class DynamicListDelete(DynamicList):
    id: int
    deleted_at: datetime


class Company(BaseModel):
    name: str

    class Config:
        orm_mode = True


class DynamicListInDBBase(DynamicList):
    id: int
    company: Company

    class Config:
        orm_mode = True


class DynamicListsWithTotal(BaseModel):
    total: int
    items: list[DynamicListInDBBase]

    class Config:
        orm_mode = True


class DynamicList4User(BaseModel):
    name: str
    description: Optional[str] = None
    created_by: str
    total: int
    updated_at: Optional[datetime] = None
    last_count: int = 0


class DynamicListInDBBase4User(DynamicList4User):
    id: int

    class Config:
        orm_mode = True


class DynamicListsWithTotal4User(BaseModel):
    total: int
    items: list[DynamicListInDBBase4User]

    class Config:
        orm_mode = True