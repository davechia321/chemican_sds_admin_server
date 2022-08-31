from typing import Optional
from datetime import datetime

from pydantic import BaseModel, EmailStr


# Shared properties
class CompanyBase(BaseModel):
    uuid: Optional[str] = None
    name: Optional[str] = ""
    customer_id: Optional[str] = ""
    next_paid_at: Optional[datetime]


# Properties to receive via API on creation
class CompanyCreate(CompanyBase):
    uuid: Optional[str] = ""
    name: Optional[str] = ""
    customer_id: Optional[str] = ""
    next_paid_at: Optional[datetime]


# Properties to receive via API on update
class CompanyUpdate(CompanyBase):
    uuid: Optional[str] = ""
    name: Optional[str] = ""
    customer_id: Optional[str] = ""
    next_paid_at: Optional[datetime]


class CompanyInDBBase(CompanyBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class Company(CompanyInDBBase):
    pass
