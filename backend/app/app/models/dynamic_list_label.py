from app.models.base_model import BaseModel
from sqlalchemy import Column, Integer, String, Text, CheckConstraint, UniqueConstraint, Index
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr


class DynamicListLabel(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list_label"

    __table_args__ = (
        UniqueConstraint('name_ja', 'type', name='uq_dynamic_list_label_name_type'),
        CheckConstraint("type IN ('law', 'business', 'region')", name='ck_dynamic_list_label_type'),
        Index('idx_dynamic_list_label_type', 'type'),
    )

    id = Column(
        Integer,
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    name_ja = Column(String(255), nullable=False)
    name_en = Column(String(255), nullable=True)
    type = Column(String(20), nullable=False)
    description = Column(Text, nullable=True)
    display_order = Column(Integer, nullable=False, default=0)

    # Relationships
    templates = relationship(
        "DynamicListTemplate",
        secondary="dynamic_list_template_label",
        back_populates="labels"
    )
