from app.models.base_model import BaseModel
from sqlalchemy import Column, Integer, ForeignKey, Index
from sqlalchemy.ext.declarative import declared_attr


class DynamicListTemplateLaw(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list_template_law"

    __table_args__ = (
        Index('idx_template_law_template_id', 'template_id'),
        Index('idx_template_law_law_id', 'law_id'),
    )

    id = Column(
        Integer,
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    template_id = Column(Integer, ForeignKey('dynamic_list_template.id', ondelete='CASCADE'), nullable=False)
    law_id = Column(Integer, ForeignKey('m_law.id', ondelete='CASCADE'), nullable=False)
