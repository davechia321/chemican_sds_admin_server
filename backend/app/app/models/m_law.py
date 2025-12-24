from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel


class MLaw(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "m_law"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True)
    name_ja = Column(String, nullable=False, server_default='-')
    name_en = Column(String, nullable=False, server_default='-')
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )

    # Relationships
    # Note: primaryjoin required because MRegulation.law_id has no ForeignKey constraint
    regulations = relationship("MRegulation", primaryjoin="MLaw.id==foreign(MRegulation.law_id)", back_populates="law", lazy="select")
    templates = relationship(
        "DynamicListTemplate",
        secondary="dynamic_list_template_law",
        back_populates="laws"
    )
