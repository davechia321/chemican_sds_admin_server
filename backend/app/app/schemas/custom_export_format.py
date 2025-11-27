from datetime import datetime
from typing import Literal

from app.schemas.base import BaseSchema


class CustomExportFormatBase(BaseSchema):
    company_id: str
    file_format: Literal["カスタムCSV"]
    export_format: str
    sort: str
    custom_format_key: str


class CustomExportFormatCreate(CustomExportFormatBase):
    pass


class CustomExportFormatResponse(CustomExportFormatBase):
    id: str
    company_name: str
    created_at: datetime
    updated_at: datetime
