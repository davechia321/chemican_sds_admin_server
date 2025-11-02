from datetime import datetime
from app.schemas.base import BaseSchema


class MLawBase(BaseSchema):
    name: str
    name_ja: str
    name_en: str


class MLaw(MLawBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class MLawsWithTotal(BaseSchema):
    total: int
    items: list[MLaw]

    model_config = {"from_attributes": True}
