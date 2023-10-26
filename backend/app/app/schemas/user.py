from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr


# Shared properties
class UserBase(BaseModel):
    uuid: Optional[str]
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = True
    role_id: Optional[int] = 0
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    middle_name: Optional[str] = None
    department: Optional[str] = None
    position: Optional[str] = None
    phone: Optional[str] = None
    company_id: Optional[str] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class UserCreate(UserBase):
    uuid: str
    email: EmailStr
    password: str
    company_id: str
    role_id: int
    first_name: str
    last_name: str
    middle_name: str
    department: str
    position: str
    phone: str
    is_active: Optional[bool] = True
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class UserUpdate(UserBase):
    password: Optional[str] = None


class UserDelete(UserBase):
    password: Optional[str] = None


class UserInDBBase(UserBase):
    id: Optional[int] = None
    created_at: Optional[datetime] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class User(UserInDBBase):
    pass


# Additional properties stored in DB
class UserInDB(UserInDBBase):
    hashed_password: str
