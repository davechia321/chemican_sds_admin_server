from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel


class MStatus(BaseModel):
    __tablename__ = "m_status"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
    name = Column(String, index=True)
