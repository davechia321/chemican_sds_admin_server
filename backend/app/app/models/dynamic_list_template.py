from app.models.base_model import BaseModel
from app.constant.enum import TemplateType, TemplateStatus
from sqlalchemy import (
    ARRAY, Column, Integer, String, Text, CHAR, Index, Enum
)
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr


class DynamicListTemplate(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list_template"

    __table_args__ = (
        Index('idx_dynamic_list_template_country_code', 'country_code'),
        Index('idx_dynamic_list_template_template_type', 'template_type'),
        Index('idx_dynamic_list_template_status', 'status'),
        Index(
            'idx_dynamic_list_template_dbt_types',
            'dbt_types',
            postgresql_using='gin'
        ),
    )

    id = Column(
        Integer,
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    name_ja = Column(String(255), nullable=False)
    name_en = Column(String(255), nullable=True)
    overview_ja = Column(Text, nullable=True)
    overview_en = Column(Text, nullable=True)
    template_type = Column(
        Enum(
            TemplateType,
            values_callable=lambda x: [e.value for e in x]
        ),
        nullable=False,
        server_default='free'
    )
    status = Column(
        Enum(
            TemplateStatus,
            values_callable=lambda x: [e.value for e in x]
        ),
        nullable=False,
        server_default='draft'
    )
    country_code = Column(CHAR(2), nullable=False, server_default='JP')
    dbt_types = Column(ARRAY(Text), nullable=True, server_default='{}')
    display_order = Column(Integer, nullable=False, default=0)

    # Relationships
    categories = relationship(
        "DynamicListCategory",
        secondary="dynamic_list_template_category",
        back_populates="templates"
    )
    labels = relationship(
        "DynamicListLabel",
        secondary="dynamic_list_template_label",
        back_populates="templates"
    )
    related_link_objects = relationship(
        "RelatedLink",
        secondary="dynamic_list_template_related_link",
        back_populates="templates",
        order_by="dynamic_list_template_related_link.c.display_order"
    )
    laws = relationship(
        "MLaw",
        secondary="dynamic_list_template_law",
        back_populates="templates"
    )
    regulations = relationship(
        "DbRegulation",
        secondary="dynamic_list_template_regulation",
        back_populates="templates"
    )
