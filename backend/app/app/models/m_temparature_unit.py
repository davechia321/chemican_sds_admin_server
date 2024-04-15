from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel


class MTemparatureUnit(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "m_temparature_unit"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True)
    created_at = Column(
        DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)
