from datetime import datetime
from typing import Optional, List

from app.schemas.base import BaseSchema
from pydantic import computed_field


# Shared properties
class DynamicListTemplateBase(BaseSchema):
    name: str
    overview: Optional[str] = None
    is_free: bool = True
    country_code: str = "JP"
    category_id: int
    law_ids: Optional[list[int]] = []
    regulation_ids: Optional[list[int]] = []
    dbt_types: Optional[list[str]] = []
    knowledge_center_urls: Optional[list[str]] = []
    related_links: Optional[list[str]] = []
    display_order: Optional[int] = None


# Properties to receive via API on creation
class DynamicListTemplateCreate(DynamicListTemplateBase):
    label_ids: Optional[list[int]] = []


# Properties to receive via API on update
class DynamicListTemplateUpdate(BaseSchema):
    name: Optional[str] = None
    overview: Optional[str] = None
    is_free: Optional[bool] = None
    country_code: Optional[str] = None
    category_id: Optional[int] = None
    law_ids: Optional[list[int]] = None
    regulation_ids: Optional[list[int]] = None
    dbt_types: Optional[list[str]] = None
    knowledge_center_urls: Optional[list[str]] = None
    related_links: Optional[list[str]] = None
    display_order: Optional[int] = None
    label_ids: Optional[list[int]] = []


# Properties stored in DB
class DynamicListTemplateInDBBase(DynamicListTemplateBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


# Properties to return to client
class DynamicListTemplate(DynamicListTemplateInDBBase):
    category: Optional[str] = None
    law_tags: List[str] = []
    business_tags: List[str] = []
    labels: Optional[list] = []

    @classmethod
    def from_orm(cls, obj):
        # Get category name
        category_name = obj.category.name if hasattr(obj, 'category') and obj.category else None

        # Get label names grouped by type
        law_tags = []
        business_tags = []
        labels_list = []

        if hasattr(obj, 'labels') and obj.labels:
            for label in obj.labels:
                labels_list.append({
                    'id': label.id,
                    'name': label.name,
                    'type': label.type,
                })
                if label.type == 'law':
                    law_tags.append(label.name)
                elif label.type == 'business':
                    business_tags.append(label.name)

        return cls(
            id=obj.id,
            name=obj.name,
            overview=obj.overview,
            is_free=obj.is_free,
            country_code=obj.country_code,
            category_id=obj.category_id,
            law_ids=obj.law_ids or [],
            regulation_ids=obj.regulation_ids or [],
            dbt_types=obj.dbt_types or [],
            knowledge_center_urls=obj.knowledge_center_urls or [],
            related_links=obj.related_links or [],
            display_order=obj.display_order,
            created_at=obj.created_at,
            updated_at=obj.updated_at,
            category=category_name,
            law_tags=law_tags,
            business_tags=business_tags,
            labels=labels_list,
        )


# Response with total count
class DynamicListTemplatesWithTotal(BaseSchema):
    total: int
    items: list[DynamicListTemplate]

    class Config:
        orm_mode = True
