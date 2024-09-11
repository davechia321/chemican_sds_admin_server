import re
from datetime import datetime
from typing import Optional, List

from pydantic import EmailStr, validator

from app.schemas.department import DepartmentResponse
from app.schemas.role import RoleResponse
from app.schemas.base import BaseSchema


# Shared properties
class UserBase(BaseSchema):
    email: EmailStr
    first_name: str
    last_name: str
    middle_name: str
    position: str
    phone: str
    deleted_at: Optional[datetime] = None

    @validator("email")
    def validate_email(cls, value):
        # カスタムのメールアドレス検証ロジックを追加
        if not is_valid_email(value):
            raise ValueError("Invalid email address")
        return value


def is_valid_email(email):
    # ここにカスタムのメールアドレス検証ロジックを実装
    # 例えば、正規表現を使用して検証することができます
    email_regex = re.compile(r"[^@]+@[^@]+\.[^@]+")
    return bool(re.match(email_regex, email))


# Shared properties
class UserResponse(UserBase):
    uuid: str
    company_id: str
    departments: List[DepartmentResponse]
    role_id: int
    role: Optional[RoleResponse] = None
    is_active: bool
    is_tfa: bool
    is_authenticator: bool
    is_sms: bool
    is_email: bool
    tfa_secret: str
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class UserCreate(UserBase):
    uuid: str
    password: str
    company_id: str
    role_id: int
    is_active: bool
    deleted_at: Optional[datetime] = None


class UserUpdate(UserBase):
    company_id: str
    role_id: int
    is_active: bool
    is_tfa: bool
    is_authenticator: bool
    is_sms: bool
    is_email: bool
    tfa_secret: str
    deleted_at: Optional[datetime] = None


class UserUpdatePassword(BaseSchema):
    password: str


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
