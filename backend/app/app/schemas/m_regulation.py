from datetime import datetime
from typing import Optional
from pydantic import Field
from app.schemas.base import BaseSchema


class MRegulationBase(BaseSchema):
    name: str
    name_ja: str
    name_en: str
    law_id: int = Field(..., ge=100000000, le=999999999, description="Law ID must be a 9-digit number")


class MRegulationCreate(MRegulationBase):
    id: int = Field(..., ge=200000000, le=299999999, description="Regulation ID must be a 9-digit number starting with 2")


class MRegulationUpdate(BaseSchema):
    name: Optional[str] = None
    name_ja: Optional[str] = None
    name_en: Optional[str] = None
    law_id: Optional[int] = Field(None, ge=100000000, le=999999999, description="Law ID must be a 9-digit number")


class MRegulation(MRegulationBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class MRegulationsWithTotal(BaseSchema):
    total: int
    items: list[MRegulation]

    model_config = {"from_attributes": True}
