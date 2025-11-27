from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


# Shared properties
class DynamicListCategoryBase(BaseSchema):
    name_ja: str
    name_en: Optional[str] = None
    description: Optional[str] = None
    display_order: Optional[int] = None


# Properties to receive via API on creation
class DynamicListCategoryCreate(DynamicListCategoryBase):
    pass


# Properties to receive via API on update
class DynamicListCategoryUpdate(DynamicListCategoryBase):
    pass


# Properties stored in DB
class DynamicListCategoryInDBBase(DynamicListCategoryBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


# Properties to return to client
class DynamicListCategory(DynamicListCategoryInDBBase):
    pass


# Response with total count
class DynamicListCategoriesWithTotal(BaseSchema):
    total: int
    items: list[DynamicListCategoryInDBBase]

    class Config:
        orm_mode = True
