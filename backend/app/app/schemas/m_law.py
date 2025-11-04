from datetime import datetime
from typing import Optional
from pydantic import Field
from app.schemas.base import BaseSchema


class MLawBase(BaseSchema):
    name: str
    name_ja: str
    name_en: str


class MLawCreate(MLawBase):
    id: int = Field(..., ge=100000000, le=999999999, description="Law ID must be a 9-digit number")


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
