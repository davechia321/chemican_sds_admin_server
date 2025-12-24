from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel


class MPlan(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "m_plan"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
    name = Column(String, index=True)
    companies = relationship("Company")
