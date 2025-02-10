from datetime import datetime
from typing import Optional

from pydantic import root_validator

from app.schemas.base import BaseSchema


class CompanyPlanScheduleBase(BaseSchema):
    id: int
    company_id: str
    next_plan_id: int
    next_attachment_limit_id: int
    scheduled_at: datetime
    migrate_sds: bool
    migrate_user: bool
    convert_company_uuids: Optional[str] = None
    deleted_at: Optional[datetime] = None

    @root_validator(pre=True)
    def validate_convert_company_uuids(cls, values):
        if (values["migrate_sds"] or values["migrate_user"]) and len(
            values["convert_company_uuids"]
        ) == 0:
            raise ValueError("convert_company_uuids is required when migrating")
        return values


class CompanyPlanScheduleCreate(CompanyPlanScheduleBase):
    id: Optional[int] = None
    company_id: str
    next_plan_id: int
    next_attachment_limit_id: int
    scheduled_at: datetime
    migrate_sds: bool
    migrate_user: bool
    convert_company_uuids: Optional[str] = None


class CompanyPlanScheduleDelete(CompanyPlanScheduleBase):
    id: int
    deleted_at: datetime


class CompanyPlanScheduleInDBBase(CompanyPlanScheduleBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


class CompanyPlanSchedule(CompanyPlanScheduleInDBBase):
    pass
