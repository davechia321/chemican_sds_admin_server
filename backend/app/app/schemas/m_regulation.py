from datetime import datetime
from typing import Optional, List
from pydantic import Field
from app.schemas.base import BaseSchema


class MRegulationBase(BaseSchema):
    name: str
    name_ja: str
    name_en: str
    law_id: int = Field(..., ge=0, description="Law ID (0 means not assigned)")


class MRegulationCreate(MRegulationBase):
    id: int = Field(..., ge=1, le=2147483647, description="Regulation ID")


class MRegulationUpdate(BaseSchema):
    name: Optional[str] = None
    name_ja: Optional[str] = None
    name_en: Optional[str] = None
    law_id: Optional[int] = Field(None, ge=0, description="Law ID (0 means not assigned)")
    db_regulation_ids: Optional[List[int]] = Field(None, description="List of linked db_regulation IDs")


class MRegulation(MRegulationBase):
    id: int
    created_at: datetime
    updated_at: datetime
    db_regulation_ids: List[int] = Field(default_factory=list, description="List of linked db_regulation IDs")

    model_config = {"from_attributes": True}


class MRegulationsWithTotal(BaseSchema):
    total: int
    items: list[MRegulation]

    model_config = {"from_attributes": True}
