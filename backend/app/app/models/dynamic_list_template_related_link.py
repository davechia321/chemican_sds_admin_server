from app.models.base_model import Base
from sqlalchemy import Column, DateTime, ForeignKey, Integer, Index, UniqueConstraint
from sqlalchemy.sql.functions import current_timestamp
from sqlalchemy.ext.declarative import declared_attr


class DynamicListTemplateRelatedLink(Base):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list_template_related_link"

    __table_args__ = (
        UniqueConstraint('template_id', 'related_link_id', name='uq_dynamic_list_template_related_link_template_link'),
        Index('idx_dynamic_list_template_related_link_template_id', 'template_id'),
        Index('idx_dynamic_list_template_related_link_link_id', 'related_link_id'),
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
    related_link_id = Column(
        Integer,
        ForeignKey("related_link.id", ondelete="CASCADE"),
        nullable=False
    )
    display_order = Column(Integer, nullable=False, default=0)
    created_at = Column(
        DateTime,
        server_default=current_timestamp(),
        nullable=False
    )
