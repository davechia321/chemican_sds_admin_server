from datetime import datetime
from typing import Optional
from pydantic import Field
from app.schemas.base import BaseSchema


class MLawBase(BaseSchema):
    name: str
    name_ja: str
    name_en: str


class MLawCreate(MLawBase):
    id: int = Field(..., ge=1, le=2147483647, description="Law ID")


class MLawUpdate(BaseSchema):
    name: Optional[str] = None
    name_ja: Optional[str] = None
    name_en: Optional[str] = None


class MLaw(MLawBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class MLawsWithTotal(BaseSchema):
    total: int
    items: list[MLaw]

    model_config = {"from_attributes": True}
