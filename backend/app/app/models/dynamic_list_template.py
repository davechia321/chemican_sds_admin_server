from app.models.base_model import BaseModel
from sqlalchemy import ARRAY, Boolean, Column, ForeignKey, Integer, String, Text, CHAR, Index
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr


class DynamicListTemplate(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list_template"

    __table_args__ = (
        Index('idx_dynamic_list_template_category_id', 'category_id'),
        Index('idx_dynamic_list_template_country_code', 'country_code'),
        Index('idx_dynamic_list_template_is_free', 'is_free'),
        Index('idx_dynamic_list_template_law_ids', 'law_ids', postgresql_using='gin'),
        Index('idx_dynamic_list_template_regulation_ids', 'regulation_ids', postgresql_using='gin'),
        Index('idx_dynamic_list_template_dbt_types', 'dbt_types', postgresql_using='gin'),
    )

    id = Column(
        Integer,
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    name = Column(String(255), nullable=False)
    overview = Column(Text, nullable=True)
    is_free = Column(Boolean, nullable=False, server_default='true')
    country_code = Column(CHAR(2), nullable=False, server_default='JP')
    category_id = Column(
        Integer,
        ForeignKey("dynamic_list_category.id"),
        nullable=False
    )
    law_ids = Column(ARRAY(Integer), nullable=True, server_default='{}')
    regulation_ids = Column(ARRAY(Integer), nullable=True, server_default='{}')
    dbt_types = Column(ARRAY(Text), nullable=True, server_default='{}')
    display_order = Column(Integer, nullable=False, default=0)

    # Relationships
    category = relationship("DynamicListCategory")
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
