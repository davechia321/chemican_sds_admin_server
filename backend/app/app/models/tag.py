from sqlalchemy import Column, Integer, DateTime, String, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel

class Tag(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "tag"

    id = Column(Integer, primary_key=True, index=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
    name = Column(String, index=True)
    company_id = Column(String, ForeignKey("company.uuid"))

    sds = relationship('Sds', secondary='sds_tag', back_populates='tags')
