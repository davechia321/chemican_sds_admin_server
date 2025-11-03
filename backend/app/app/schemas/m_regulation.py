from datetime import datetime
from typing import Optional
from app.schemas.base import BaseSchema


class MRegulationBase(BaseSchema):
    name: str
    name_ja: str
    name_en: str
    law_id: int


class MRegulationCreate(MRegulationBase):
    id: int


class MRegulationUpdate(BaseSchema):
    name: Optional[str] = None
    name_ja: Optional[str] = None
    name_en: Optional[str] = None
    law_id: Optional[int] = None


class MRegulation(MRegulationBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class MRegulationsWithTotal(BaseSchema):
    total: int
    items: list[MRegulation]

    model_config = {"from_attributes": True}
