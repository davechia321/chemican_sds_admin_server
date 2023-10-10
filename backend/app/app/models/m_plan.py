from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel


class MPlan(BaseModel):
    __tablename__ = "m_plan"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
    name = Column(String, index=True)
    companies = relationship("Company")
