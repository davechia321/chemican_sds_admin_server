from datetime import date, datetime
from typing import Any, List, Optional

from app.schemas.sds_product import (SdsProductBase, SdsProductCreate,
                                     SdsProductUpdate)
from app.schemas.sds_section8 import (SdsSection8Base, SdsSection8Create,
                                      SdsSection8Update)
from app.schemas.sds_section14 import (SdsSection14Base, SdsSection14Create,
                                       SdsSection14Update)
from app.schemas.sds_type import SdsTypeBase, SdsTypeCreate, SdsTypeUpdate
from pydantic import BaseModel


# Shared properties
class SdsBase(BaseModel):
    id: int
    uuid: str
    name: str
    timestamp: int
    company_id: str
    created_by: str
    created_department: str
    updated_by: str
    note: str
    admin_note: str
    status_id: int
    sds_products: List[SdsProductBase]
    sds_section8_list: List[SdsSection8Base]
    sds_section14: SdsSection14Base
    sds_type: Optional[SdsTypeBase] = None
    published_at: Optional[str] = None
    revised_at: Optional[str] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class SdsCreate(SdsBase):
    name: str
    replaced_name: str
    timestamp: int
    company_id: str
    created_by: str
    created_department: str
    updated_by: str
    note: str
    admin_note: str
    status_id: int
    sds_products: List[SdsProductCreate]
    sds_section8_list: List[SdsSection8Create]
    sds_section14: SdsSection14Create
    sds_type: Optional[SdsTypeCreate] = None
    published_at: Optional[str] = None
    revised_at: Optional[str] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class SdsUpdate(SdsBase):
    name: str
    replaced_name: str
    timestamp: int
    company_id: str
    created_by: Optional[str] = None
    created_department: Optional[str] = None
    updated_by: str
    note: str
    admin_note: str
    status_id: int
    sds_products: List[SdsProductUpdate]
    sds_section8_list: List[SdsSection8Update]
    sds_section14: SdsSection14Update
    sds_type: Optional[SdsTypeUpdate] = None
    published_at: Optional[str] = None
    revised_at: Optional[str] = None
    deleted_at: Optional[datetime] = None


class SdsUpdateStatusId(BaseModel):
    status_id: int


class SdsFile(BaseModel):
    sds_uuid: str
    filename: str
    replaced_name: str
    upload_filename: str
    timestamp: int
    gcs_signed_url: Optional[str] = None
    note: Optional[str] = None


class SdsReanalysis(BaseModel):
    comment: str


class SdsFileResponse(SdsFile):
    class Config:
        orm_mode = True


class SdsInDBBase(SdsBase):
    uuid: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class Sds(SdsInDBBase):
    pass


# Additional properties stored in DB
class SdsInDB(SdsInDBBase):
    hashed_password: str


class SdsProductForUser(BaseModel):
    name: str

    class Config:
        orm_mode = True


class CreatedUser(BaseModel):
    first_name: str
    middle_name: str
    last_name: str
    department: str

    class Config:
        orm_mode = True


class DynamicListResult(BaseModel):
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


class SdsForUser(BaseModel):
    uuid: str
    name: str
    replaced_name: str
    timestamp: int
    company_id: str
    created_department: Optional[str] = None
    created_user: Optional[CreatedUser] = None
    dynamic_list_result: Optional[List[DynamicListResult]] = None
    updated_by: str
    note: str
    status_id: int
    sds_products: List[SdsProductForUser]
    published_at: Optional[date] = None
    revised_at: Optional[date] = None
    deleted_at: Optional[datetime] = None

    class Config:
        orm_mode = True
