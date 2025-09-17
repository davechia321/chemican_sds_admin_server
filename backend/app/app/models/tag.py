from app.models.base_model import BaseModel
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship


class Tag(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "tag"

    id = Column(Integer, primary_key=True, index=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
    name = Column(String, index=True)
    company_id = Column(String, ForeignKey("company.uuid"))
    color = Column(String, default=0)

    sds = relationship('Sds', secondary='sds_tag', back_populates='tags')
    deleted_at = Column(DateTime, nullable=True, default=None)
