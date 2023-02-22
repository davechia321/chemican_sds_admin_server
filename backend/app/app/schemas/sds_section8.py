from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class SdsSection8Base(BaseModel):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    skin_protection: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8Create(SdsSection8Base):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    skin_protection: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8Update(SdsSection8Base):
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    skin_protection: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8ACGIHBase(BaseModel):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category: str
    ppm: str
    amount: str
    other: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8ACGIHCreate(SdsSection8ACGIHBase):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category: str
    ppm: str
    amount: str
    other: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8ACGIHUpdate(SdsSection8ACGIHBase):
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category: str
    ppm: str
    amount: str
    other: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8JSOHBase(BaseModel):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category_concentration: str
    category_dust: str
    category_dust_respirable: str
    ppm: str
    amount: str
    other: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8JSOHCreate(SdsSection8JSOHBase):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category_concentration: str
    category_dust: str
    category_dust_respirable: str
    ppm: str
    amount: str
    other: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8JSOHUpdate(SdsSection8JSOHBase):
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category_concentration: str
    category_dust: str
    category_dust_respirable: str
    ppm: str
    amount: str
    other: str
    deleted_at: Optional[datetime] = None


# Shared properties
class SdsSection8DNELDMELBase(BaseModel):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category_user: str
    category_term: str
    category_dust_route: str
    category_measurement: str
    ppm: str
    amount: str
    other: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsSection8DNELDMELCreate(SdsSection8DNELDMELBase):
    sds_id: Optional[str]
    sds_product_id: Optional[int]
    category_user: str
    category_term: str
    category_dust_route: str
    category_measurement: str
    ppm: str
    amount: str
    other: str
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsSection8DNELDMELUpdate(SdsSection8DNELDMELBase):
    sds_id: Optional[str] = None
    sds_product_id: Optional[int] = None
    category_user: str
    category_term: str
    category_dust_route: str
    category_measurement: str
    ppm: str
    amount: str
    other: str
    deleted_at: Optional[datetime] = None
