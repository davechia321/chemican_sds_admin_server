from datetime import datetime
from typing import Optional
from app.schemas.base import BaseSchema


class CompanyPeriodicExportSettingBase(BaseSchema):
    id: int
    company_id: str
    user_id: str
    name: str
    description: Optional[str] = None
    export_type: str
    export_file_format: str
    export_format: Optional[str] = None
    export_character_code: Optional[str] = None
    export_time: str
    export_frequency: str
    export_date_pattern: Optional[str] = None
    export_day_of_week: Optional[str] = None
    cc_user_ids: Optional[str] = None
    next_execute_at: Optional[datetime] = None
    last_execute_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class CompanyPeriodicExportSettingCreate(CompanyPeriodicExportSettingBase):
    id: Optional[int] = None


class CompanyPeriodicExportSettingInDBBase(CompanyPeriodicExportSettingBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True
