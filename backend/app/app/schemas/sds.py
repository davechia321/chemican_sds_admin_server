from datetime import date, datetime
from typing import List, Optional

from app.schemas import DepartmentResponse
from app.schemas.base import BaseSchema
from app.schemas.sds_product import (SdsProductBase, SdsProductCreate,
                                     SdsProductResponse, SdsProductUpdate)
from app.schemas.sds_section8 import (SdsSection8Base, SdsSection8Create,
                                      SdsSection8Response, SdsSection8Update)
from app.schemas.sds_section14 import (SdsSection14Base, SdsSection14Create,
                                       SdsSection14Response,
                                       SdsSection14Update)
from app.schemas.sds_type import (SdsTypeBase, SdsTypeCreate, SdsTypeResponse,
                                  SdsTypeUpdate)
from pydantic import Field

from .tag import TagBase, TagWithSds


# Shared properties
class SdsBase(BaseSchema):
    name: str
    updated_by: Optional[str]
    note: str
    admin_note: str
    status_id: int
    sds_products: List[SdsProductBase]
    sds_section8_list: List[SdsSection8Base]
    sds_section14: SdsSection14Base
    sds_type: Optional[SdsTypeBase] = None
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    supplier_confirmed_at: Optional[date] = None
    deleted_at: Optional[datetime] = None
    tag_ids: Optional[List[int]] = Field(default=[], description="List of tag IDs associated with the SDS")


# Shared properties
class SdsResponse(SdsBase):
    id: int
    uuid: str
    company_id: str
    timestamp: int
    created_by: Optional[str]
    namen: str
    replaced_name: str
    sds_products: List[SdsProductResponse]
    sds_section8_list: List[SdsSection8Response]
    sds_section14: SdsSection14Response
    sds_type: Optional[SdsTypeResponse] = None
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None
    tags: List[TagBase] = Field(default=[], description="Tags associated with the SDS")

    class Config:
        orm_mode = True


# Properties to receive via API on creation
class SdsCreateFromAI(BaseSchema):
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    pass


# Properties to receive via API on creation
class SdsCreate(SdsBase):
    uuid: str
    created_by: str
    replaced_name: str
    company_id: str
    timestamp: int
    sds_products: List[SdsProductCreate]
    sds_section8_list: List[SdsSection8Create]
    sds_section14: SdsSection14Create
    sds_type: Optional[SdsTypeCreate] = None
    id: Optional[int] = None
    deleted_at: Optional[datetime] = None
    pass


# Properties to receive via API on update
class SdsUpdate(SdsBase):
    id: Optional[int] = None
    sds_products: List[SdsProductUpdate]
    sds_section8_list: List[SdsSection8Update]
    sds_section14: SdsSection14Update
    sds_type: Optional[SdsTypeUpdate] = None
    deleted_at: Optional[datetime] = None
    pass


# Properties to receive via API on update
class SdsDelete(BaseSchema):
    deleted_at: Optional[datetime] = None
    pass


class SdsUpdateStatusId(BaseSchema):
    status_id: int
    pass


class SdsFile(BaseSchema):
    sds_uuid: str
    filename: str
    replaced_name: str
    upload_filename: str
    timestamp: int
    gcs_signed_url: Optional[str] = None
    note: Optional[str] = None

class SdsFileWithTag(SdsFile):
    tags: Optional[List[TagWithSds]] = None

class SdsReanalysis(BaseSchema):
    comment: str


class SdsProductForUser(BaseSchema):
    name: str


class CreatedUser(BaseSchema):
    first_name: str
    middle_name: str
    last_name: str
    departments: List[DepartmentResponse]

    class Config:
        orm_mode = True


class DynamicListResult(BaseSchema):
    id: int
    dynamic_list_id: int
    sds_id: str
    company_id: str
    user_id: Optional[str] = None
    source: Optional[int] = None
    cause: Optional[str] = None
    note: Optional[str] = None

    class Config:
        orm_mode = True


class SdsForUser(BaseSchema):
    uuid: str
    name: str
    replaced_name: str
    timestamp: int
    company_id: str
    departments: List[DepartmentResponse]
    created_user: Optional[CreatedUser] = None
    dynamic_list_result: Optional[List[DynamicListResult]] = None
    updated_by: Optional[str] = None
    note: str
    status_id: int
    sds_products: List[SdsProductForUser]
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    deleted_at: Optional[datetime] = None

    class Config:
        orm_mode = True
