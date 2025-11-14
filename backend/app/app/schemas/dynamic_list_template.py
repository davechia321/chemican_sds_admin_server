from datetime import datetime
from typing import Optional, List

from app.schemas.base import BaseSchema
from app.schemas.related_link import RelatedLink
from app.constant.enum import TemplateType


# Shared properties
class DynamicListTemplateBase(BaseSchema):
    name: str
    overview: Optional[str] = None
    template_type: TemplateType = TemplateType.FREE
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
    template_type: Optional[TemplateType] = None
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

    model_config = {"from_attributes": True}


# Properties to return to client
class DynamicListTemplate(DynamicListTemplateInDBBase):
    categories: List[str] = []
    law_tags: List[str] = []
    business_tags: List[str] = []
    labels: Optional[list] = []
    related_link_objects: Optional[List[RelatedLink]] = []

    @classmethod
    def from_orm(cls, obj):
        """Convert ORM model to Pydantic schema."""
        # Extract category information
        category_names = []
        category_ids = []
        for category in obj.categories or []:
            category_names.append(category.name)
            category_ids.append(category.id)

        # Extract and group labels by type
        law_tags = []
        business_tags = []
        labels_list = []

        for label in obj.labels or []:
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

        # Extract law and regulation IDs from relationships
        law_ids_list = (
            [law.id for law in obj.laws]
            if hasattr(obj, 'laws') and obj.laws
            else []
        )
        regulation_ids_list = (
            [reg.id for reg in obj.regulations]
            if hasattr(obj, 'regulations') and obj.regulations
            else []
        )

        return cls(
            id=obj.id,
            name=obj.name,
            overview=obj.overview,
            template_type=obj.template_type,
            country_code=obj.country_code,
            category_ids=category_ids,
            law_ids=law_ids_list,
            regulation_ids=regulation_ids_list,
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

    model_config = {"from_attributes": True}
