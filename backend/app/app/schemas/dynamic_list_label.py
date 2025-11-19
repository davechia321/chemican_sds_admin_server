from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


# Shared properties
class DynamicListLabelBase(BaseSchema):
    name_ja: str
    name_en: Optional[str] = None
    type: str  # 'law' or 'business'
    description: Optional[str] = None
    display_order: Optional[int] = None


# Properties to receive via API on creation
class DynamicListLabelCreate(DynamicListLabelBase):
    pass


# Properties to receive via API on update
class DynamicListLabelUpdate(DynamicListLabelBase):
    pass


# Properties stored in DB
class DynamicListLabelInDBBase(DynamicListLabelBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


# Properties to return to client
class DynamicListLabel(DynamicListLabelInDBBase):
    pass


# Response with total count
class DynamicListLabelsWithTotal(BaseSchema):
    total: int
    items: list[DynamicListLabelInDBBase]

    class Config:
        orm_mode = True
