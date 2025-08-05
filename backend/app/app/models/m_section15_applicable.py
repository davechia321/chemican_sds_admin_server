from sqlalchemy import Column, DateTime, Integer, String, Sequence
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel


class MSection15Applicable(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "m_section15_applicable"

    id = Column(
        Integer,
        Sequence("m_section15_applicable_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    name_en = Column(String, nullable=False)
    name_jp = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
