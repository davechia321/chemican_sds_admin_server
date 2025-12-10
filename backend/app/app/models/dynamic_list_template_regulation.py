from app.models.base_model import BaseModel
from sqlalchemy import Column, Integer, ForeignKey, Index
from sqlalchemy.ext.declarative import declared_attr


class DynamicListTemplateRegulation(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list_template_regulation"

    __table_args__ = (
        Index('idx_template_regulation_template_id', 'template_id'),
        Index('idx_template_regulation_regulation_id', 'regulation_id'),
    )

    id = Column(
        Integer,
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    template_id = Column(Integer, ForeignKey('dynamic_list_template.id', ondelete='CASCADE'), nullable=False)
    regulation_id = Column(Integer, ForeignKey('db_regulation.id', ondelete='CASCADE'), nullable=False)
