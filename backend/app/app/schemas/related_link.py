from datetime import datetime
from typing import Optional, Literal
from pydantic import BaseModel, Field, field_validator
from app.constant.enum import RelatedLinkType


class RelatedLinkBase(BaseModel):
    name_ja: str = Field(..., max_length=255)
    name_en: Optional[str] = Field(None, max_length=255)
    url: str
    type: RelatedLinkType

    @field_validator('type', mode='before')
    @classmethod
    def validate_type(cls, v):
        # If it's already a RelatedLinkType enum, return it
        if isinstance(v, RelatedLinkType):
            return v

        # Convert string to lowercase
        v_lower = v.lower() if isinstance(v, str) else str(v).lower()

        # Map string values to enum
        if v_lower == 'knowledge_center':
            return RelatedLinkType.KNOWLEDGE_CENTER
        elif v_lower == 'related':
            return RelatedLinkType.RELATED
        else:
            raise ValueError('type must be either "knowledge_center" or "related"')


class RelatedLinkCreate(RelatedLinkBase):
    pass


class RelatedLinkUpdate(BaseModel):
    name_ja: Optional[str] = Field(None, max_length=255)
    name_en: Optional[str] = Field(None, max_length=255)
    url: Optional[str] = None
    type: Optional[RelatedLinkType] = None

    @field_validator('type', mode='before')
    @classmethod
    def validate_type(cls, v):
        if v is None:
            return v

        # If it's already a RelatedLinkType enum, return it
        if isinstance(v, RelatedLinkType):
            return v

        # Convert string to lowercase
        v_lower = v.lower() if isinstance(v, str) else str(v).lower()

        # Map string values to enum
        if v_lower == 'knowledge_center':
            return RelatedLinkType.KNOWLEDGE_CENTER
        elif v_lower == 'related':
            return RelatedLinkType.RELATED
        else:
            raise ValueError('type must be either "knowledge_center" or "related"')


class RelatedLink(RelatedLinkBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        orm_mode = True


class RelatedLinksWithTotal(BaseModel):
    total: int
    items: list[RelatedLink]
