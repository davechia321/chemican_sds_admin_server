from datetime import datetime
from typing import Optional
from app.schemas.base import BaseSchema


class BulkUploadQueueBase(BaseSchema):
    id: int
    job_id: int
    file_id: str
    file_name: str
    file_size: str
    status: str
    result: Optional[str] = None
    started_at: Optional[datetime] = None
    finished_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None


class BulkUploadQueueCreate(BulkUploadQueueBase):
    id: Optional[int] = None


class BulkUploadQueueInDBBase(BulkUploadQueueBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True
