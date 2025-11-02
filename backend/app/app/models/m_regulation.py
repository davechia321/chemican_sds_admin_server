from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.ext.declarative import declared_attr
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
