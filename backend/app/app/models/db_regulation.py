from sqlalchemy import Column, DateTime, Integer, ForeignKey, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel


class DbRegulation(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "db_regulation"

    id = Column(Integer, primary_key=True, index=True)
    name_ja = Column(String(500), nullable=True)
    name_en = Column(String(500), nullable=True)
    law_id = Column(Integer, ForeignKey("m_law.id"), nullable=True)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )

    # Relationships
    law = relationship(
        "MLaw",
        primaryjoin="DbRegulation.law_id==MLaw.id",
        lazy="select"
    )
    m_regulations = relationship(
        "MRegulation",
        secondary="regulation_mapping",
        back_populates="db_regulations",
        lazy="select"
    )
    templates = relationship(
        "DynamicListTemplate",
        secondary="dynamic_list_template_regulation",
        back_populates="regulations"
    )
