from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class SdsSection2LabelBase(BaseModel):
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
    sds_id: str
    sds_product_id: int
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2LabelCreate(SdsSection2LabelBase):
    id: Optional[int] = None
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
    sds_id: str
    sds_product_id: int
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection2LabelUpdate(SdsSection2LabelBase):
    id: Optional[int]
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
    sds_id: str
    sds_product_id: int
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection2LabelDelete(SdsSection2LabelBase):
    id: Optional[int] = None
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
    sds_id: str
    sds_product_id: int
    deleted_at: Optional[datetime] = None


class SdsSection2LabelInDBBase(SdsSection2LabelBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class SdsSection2Label(SdsSection2LabelInDBBase):
    pass


# Additional properties stored in DB
class SdsSection2LabelInDB(SdsSection2LabelInDBBase):
    hashed_password: str
