from datetime import datetime
from typing import Optional

from app.schemas.base import BaseSchema


# Shared properties
class SdsSection2LabelBase(BaseSchema):
    bomb: bool
    fire: bool
    fire_circle: bool
    gas: bool
    toxic: bool
    corrosion: bool
    exclamation: bool
    health: bool
    environment: bool
    signal_words: str
    signal_word_id: Optional[str]
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection2LabelResponse(SdsSection2LabelBase):
    id: int
    sds_id: str
    sds_product_id: int
    created_at: datetime
    updated_at: datetime


# Properties to receive via API on creation
class SdsSection2LabelCreate(SdsSection2LabelBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    pass


# Properties to receive via API on update
class SdsSection2LabelUpdate(SdsSection2LabelBase):
    id: Optional[int] = None
    sds_id: str
    sds_product_id: Optional[int] = None
    pass
