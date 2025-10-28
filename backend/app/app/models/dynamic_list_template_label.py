from app.models.base_model import Base
from sqlalchemy import Column, DateTime, ForeignKey, Integer, Index, UniqueConstraint
from sqlalchemy.sql.functions import current_timestamp
from sqlalchemy.ext.declarative import declared_attr


class DynamicListTemplateLabel(Base):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list_template_label"

    __table_args__ = (
        UniqueConstraint('template_id', 'label_id', name='uq_dynamic_list_template_label_template_label'),
        Index('idx_dynamic_list_template_label_template_id', 'template_id'),
        Index('idx_dynamic_list_template_label_label_id', 'label_id'),
    )

    id = Column(
        Integer,
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    template_id = Column(
        Integer,
        ForeignKey("dynamic_list_template.id", ondelete="CASCADE"),
        nullable=False
    )
    label_id = Column(
        Integer,
        ForeignKey("dynamic_list_label.id", ondelete="CASCADE"),
        nullable=False
    )
    created_at = Column(
        DateTime,
        server_default=current_timestamp(),
        nullable=False
    )
