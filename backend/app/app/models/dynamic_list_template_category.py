from app.models.base_model import BaseModel
from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr


class DynamicListCategory(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list_category"

    id = Column(
        Integer,
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    name_ja = Column(String(255), nullable=False)
    name_en = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    display_order = Column(Integer, nullable=False, default=0)

    # Relationships
    templates = relationship(
        "DynamicListTemplate",
        secondary="dynamic_list_template_category",
        back_populates="categories"
    )
