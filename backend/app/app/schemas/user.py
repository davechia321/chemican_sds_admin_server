from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr


# Shared properties
class UserBase(BaseModel):
    uuid: Optional[str]
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = True
    is_superuser: bool = False
    role_id: Optional[int] = 0
    name: Optional[str] = None
    company_id: Optional[str] = None
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class UserCreate(UserBase):
    uuid: str
    email: EmailStr
    password: str
    company_id: str
    role_id: int
    name: str
    is_active: Optional[bool] = True
    deleted_at: Optional[datetime] = None


# Properties to receive via API on update
class UserUpdate(UserBase):
    password: Optional[str] = None


class UserDelete(UserBase):
    password: Optional[str] = None


class UserInDBBase(UserBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class User(UserInDBBase):
    pass


# Additional properties stored in DB
class UserInDB(UserInDBBase):
    hashed_password: str
