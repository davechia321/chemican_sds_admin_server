from datetime import datetime
from typing import Optional, List

from app.schemas.base import BaseSchema


# Shared properties
class DynamicList(BaseSchema):
    name: str
    description: Optional[str] = None
    created_by: str
    query: str
    highlight: Optional[List[int]] = []
    law_ids: Optional[List[int]] = None
    regulation_ids: Optional[List[int]] = None
    dbt_types: Optional[List[str]] = None
    link: Optional[str] = None
    company_id: str
    last_count: int = 0
    is_query_ready: bool
    suspended_at: Optional[datetime] = None
    pass


# Shared properties
class DynamicListResponse(BaseSchema):
    id: int
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None
    pass


# Properties to receive via API on creation
class DynamicListCreate(DynamicList):
    pass


# Properties to receive via API on update
class DynamicListUpdate(DynamicList):
    pass


class DynamicListDelete(DynamicList):
    id: int
    deleted_at: datetime


class Company(BaseSchema):
    name: str

    class Config:
        orm_mode = True


class DynamicListInDBBase(DynamicList):
    id: int
    company: Company

    class Config:
        orm_mode = True


class DynamicListsWithTotal(BaseSchema):
    total: int
    items: list[DynamicListInDBBase]

    class Config:
        orm_mode = True
