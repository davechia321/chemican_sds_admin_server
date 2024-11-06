from datetime import datetime
from typing import Optional
from app.schemas.base import BaseSchema


class BulkUploadJobBase(BaseSchema):
    id: int
    folder_id: str
    execute_admin_user_id: str
    company_id: str
    upload_user_id: str
    department_id: Optional[str] = None
    title: str
    started_at: Optional[datetime] = None
    finished_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class BulkUploadJobCreate(BulkUploadJobBase):
    id: Optional[int] = None


class BulkUploadJobInDBBase(BulkUploadJobBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True
