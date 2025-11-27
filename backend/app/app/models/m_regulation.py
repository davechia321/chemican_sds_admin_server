from sqlalchemy import Column, DateTime, Integer, ForeignKey, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel


class MRegulation(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "m_regulation"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True)
    name_ja = Column(String, nullable=False, server_default='-')
    name_en = Column(String, nullable=False, server_default='-')
    law_id = Column(Integer, nullable=False, server_default='0')
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )

    # Relationships
    # Note: No ForeignKey constraint to allow law_id=0 (unassigned)
    # Using foreign() in primaryjoin to explicitly mark the foreign key side
    law = relationship("MLaw", primaryjoin="foreign(MRegulation.law_id)==MLaw.id", back_populates="regulations", lazy="select")
    templates = relationship(
        "DynamicListTemplate",
        secondary="dynamic_list_template_regulation",
        back_populates="regulations"
    )
    db_regulations = relationship(
        "DbRegulation",
        secondary="regulation_mapping",
        back_populates="m_regulations",
        lazy="select"
    )
