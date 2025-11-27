from datetime import datetime
from typing import Optional, List
from pydantic import Field
from app.schemas.base import BaseSchema


class DbRegulationBase(BaseSchema):
    name_ja: str
    name_en: str
    law_id: int = Field(..., ge=0, description="Law ID")


class DbRegulationCreate(DbRegulationBase):
    id: int = Field(..., ge=1, description="Regulation ID")


class DbRegulationUpdate(BaseSchema):
    name_ja: Optional[str] = None
    name_en: Optional[str] = None
    law_id: Optional[int] = Field(None, ge=0, description="Law ID")
    m_regulation_ids: Optional[List[int]] = Field(None, description="List of linked m_regulation IDs")


class DbRegulation(DbRegulationBase):
    id: int
    created_at: datetime
    updated_at: datetime
    m_regulation_ids: List[int] = Field(default_factory=list, description="List of linked m_regulation IDs")

    model_config = {"from_attributes": True}


class DbRegulationsWithTotal(BaseSchema):
    total: int
    items: list[DbRegulation]

    model_config = {"from_attributes": True}
