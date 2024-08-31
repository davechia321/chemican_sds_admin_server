import re
from datetime import datetime
from typing import Optional, List

from pydantic import EmailStr, validator

from app.schemas.department import DepartmentResponse
from app.schemas.role import RoleResponse
from app.schemas.base import BaseSchema


# Shared properties
class AdminUserBase(BaseSchema):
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
class AdminUserResponse(AdminUserBase):
    uuid: str
    company_id: str
    role_id: int
    role: Optional[RoleResponse] = None
    is_active: bool
    is_authenticator: bool
    is_sms: bool
    is_email: bool
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None


# Properties to receive via API on creation
class AdminUserCreate(AdminUserBase):
    uuid: str
    password: str
    company_id: str
    role_id: int
    is_active: bool
    deleted_at: Optional[datetime] = None


class AdminUserUpdate(AdminUserBase):
    company_id: str
    role_id: int
    is_active: bool
    is_authenticator: bool
    is_sms: bool
    is_email: bool
    deleted_at: Optional[datetime] = None


class AdminUserUpdatePassword(BaseSchema):
    password: str


class AdminUserDelete(AdminUserBase):
    password: Optional[str] = None


class AdminUserInDBBase(AdminUserBase):
    id: Optional[int] = None
    created_at: Optional[datetime] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class AdminUser(AdminUserInDBBase):
    pass


# Additional properties stored in DB
class AdminUserInDB(AdminUserInDBBase):
    hashed_password: str
