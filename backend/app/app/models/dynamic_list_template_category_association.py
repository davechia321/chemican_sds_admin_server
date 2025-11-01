from app.models.base_model import BaseModel
from sqlalchemy import Column, Integer, ForeignKey, Index
from sqlalchemy.ext.declarative import declared_attr


class DynamicListTemplateCategoryAssociation(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list_template_category"

    __table_args__ = (
        Index('idx_template_category_template_id', 'template_id'),
        Index('idx_template_category_category_id', 'category_id'),
    )

    id = Column(
        Integer,
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    template_id = Column(
        Integer,
        ForeignKey("dynamic_list_template.id", ondelete='CASCADE'),
        nullable=False
    )
    category_id = Column(
        Integer,
        ForeignKey("dynamic_list_category.id", ondelete='CASCADE'),
        nullable=False
    )
