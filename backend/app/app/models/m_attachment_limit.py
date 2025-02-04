from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel


class MAttachmentLimit(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "m_attachment_limit"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True)
    companies = relationship("Company")
