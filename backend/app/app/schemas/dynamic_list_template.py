from datetime import datetime
from typing import Optional, List

from app.schemas.base import BaseSchema
from app.schemas.related_link import RelatedLink
from pydantic import computed_field


# Shared properties
class DynamicListTemplateBase(BaseSchema):
    name: str
    overview: Optional[str] = None
    is_free: bool = True
    country_code: str = "JP"
    category_ids: list[int] = []
    law_ids: Optional[list[int]] = []
    regulation_ids: Optional[list[int]] = []
    dbt_types: Optional[list[str]] = []
    display_order: Optional[int] = None


# Properties to receive via API on creation
class DynamicListTemplateCreate(DynamicListTemplateBase):
    label_ids: Optional[list[int]] = []
    related_link_ids: Optional[list[int]] = []


# Properties to receive via API on update
class DynamicListTemplateUpdate(BaseSchema):
    name: Optional[str] = None
    overview: Optional[str] = None
    is_free: Optional[bool] = None
    country_code: Optional[str] = None
    category_ids: Optional[list[int]] = None
    law_ids: Optional[list[int]] = None
    regulation_ids: Optional[list[int]] = None
    dbt_types: Optional[list[str]] = None
    display_order: Optional[int] = None
    label_ids: Optional[list[int]] = []
    related_link_ids: Optional[list[int]] = []


# Properties stored in DB
class DynamicListTemplateInDBBase(DynamicListTemplateBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


# Properties to return to client
class DynamicListTemplate(DynamicListTemplateInDBBase):
    categories: List[str] = []
    law_tags: List[str] = []
    business_tags: List[str] = []
    labels: Optional[list] = []
    related_link_objects: Optional[List[RelatedLink]] = []

    @classmethod
    def from_orm(cls, obj):
        # Get category names
        category_names = []
        category_ids = []
        if hasattr(obj, 'categories') and obj.categories:
            for category in obj.categories:
                category_names.append(category.name)
                category_ids.append(category.id)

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

        # Get related link objects
        related_link_objects_list = []
        if hasattr(obj, 'related_link_objects') and obj.related_link_objects:
            related_link_objects_list = [
                RelatedLink.from_orm(link) for link in obj.related_link_objects
            ]

        return cls(
            id=obj.id,
            name=obj.name,
            overview=obj.overview,
            is_free=obj.is_free,
            country_code=obj.country_code,
            category_ids=category_ids,
            law_ids=obj.law_ids or [],
            regulation_ids=obj.regulation_ids or [],
            dbt_types=obj.dbt_types or [],
            display_order=obj.display_order,
            created_at=obj.created_at,
            updated_at=obj.updated_at,
            categories=category_names,
            law_tags=law_tags,
            business_tags=business_tags,
            labels=labels_list,
            related_link_objects=related_link_objects_list,
        )


# Response with total count
class DynamicListTemplatesWithTotal(BaseSchema):
    total: int
    items: list[DynamicListTemplate]

    class Config:
        orm_mode = True
