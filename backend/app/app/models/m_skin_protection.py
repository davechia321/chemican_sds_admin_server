from sqlalchemy import Column, DateTime, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel


class MSkinProtection(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "m_skin_protection"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, index=True)
    name_jp = Column(String)
    name_en = Column(String)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
