from datetime import datetime
from typing import Optional, List

from app.schemas.base import BaseSchema

from app.constant.enum import PlanId, AttachmentLimitId, CountryCode
from app.schemas.company_feature import CompanyFeatureResponse
from app.schemas.company_plan_schedule import CompanyPlanScheduleCreate
from app.schemas.user import UserCreate, UserResponse, UserUpdate


# Shared properties
class CompanyBase(BaseSchema):
    uuid: Optional[str] = None
    name: Optional[str] = ""
    phone: Optional[str] = ""
    customer_id: Optional[str] = ""
    subscription_id: str
    country_code: Optional[str] = CountryCode.JP.value
    plan_id: Optional[int] = PlanId.FREE
    attachment_limit_id: Optional[int] = AttachmentLimitId.LIMIT_1
    next_paid_at: Optional[datetime]
    subscribed_at: Optional[datetime]
    renewed_at: Optional[datetime]
    deleted_at: Optional[datetime] = None


# Shared properties
class CompanyResponse(BaseSchema):
    uuid: str
    name: str
    phone: str
    customer_id: Optional[str] = ""
    subscription_id: str
    country_code: Optional[str] = CountryCode.JP.value
    plan_id: int
    next_paid_at: Optional[datetime]
    subscribed_at: Optional[datetime]
    renewed_at: Optional[datetime]
    deleted_at: Optional[datetime] = None
    users: Optional[List[UserResponse]] = None


class CompanySummaryResponse(BaseSchema):
    uuid: str
    name: str
    plan_id: int
    subscribed_at: Optional[datetime]
    renewed_at: Optional[datetime]
    created_at: Optional[datetime]
    scheduled_at: Optional[datetime] = None
    next_plan_id: Optional[int] = None
    contact_name: Optional[str] = None
    contact_email: Optional[str] = None


class CompanyDetailResponse(BaseSchema):
    uuid: str
    name: str
    phone: str
    customer_id: Optional[str] = ""
    subscription_id: str
    country_code: Optional[str] = CountryCode.JP.value
    plan_id: int
    attachment_limit_id: int
    next_paid_at: Optional[datetime]
    subscribed_at: Optional[datetime]
    renewed_at: Optional[datetime]
    deleted_at: Optional[datetime] = None
    company_active_features: Optional[List[CompanyFeatureResponse]] = []


# Properties to receive via API on creation
class CompanyCreate(CompanyBase):
    name: Optional[str] = ""
    phone: Optional[str] = ""
    customer_id: Optional[str] = ""
    subscription_id: str
    plan_id: Optional[int] = PlanId.FREE
    next_paid_at: Optional[datetime] = None
    subscribed_at: Optional[datetime] = None
    renewed_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
    users: Optional[List[UserCreate]] = None


# Properties to receive via API on update
class CompanyUpdate(CompanyBase):
    uuid: str
    name: str
    phone: str
    customer_id: str
    subscription_id: str
    plan_id: int
    attachment_limit_id: int
    next_paid_at: Optional[datetime] = None
    subscribed_at: Optional[datetime] = None
    renewed_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None
    users: Optional[List[UserUpdate]] = None
    company_plan_schedule: Optional[CompanyPlanScheduleCreate] = None


class CompanyInDBBase(CompanyBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class Company(CompanyInDBBase):
    pass
