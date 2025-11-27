from app.models.base_model import BaseModel
from app.constant.enum import RelatedLinkType
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Index,
    Enum as SQLAlchemyEnum,
)
from sqlalchemy.orm import relationship


class RelatedLink(BaseModel):
    __tablename__ = "related_link"

    __table_args__ = (
        Index('idx_related_link_type', 'type'),
    )

    id = Column(
        Integer,
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    name_ja = Column(String(255), nullable=False)
    name_en = Column(String(255), nullable=True)
    url = Column(Text, nullable=False)
    type = Column(
        SQLAlchemyEnum(
            RelatedLinkType,
            values_callable=lambda obj: [e.value for e in obj],
            create_type=False,
        ),
        nullable=False,
    )

    # Relationships
    templates = relationship(
        "DynamicListTemplate",
        secondary="dynamic_list_template_related_link",
        back_populates="related_link_objects"
    )
