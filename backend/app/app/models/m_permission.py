from sqlalchemy import Column, DateTime, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class MPermission(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "m_permission"

    id = Column(String, primary_key=True, index=True, unique=True)
    name = Column(String, server_default="", nullable=False, comment="権限名")
    roles = relationship("MRole", secondary="role_permission", back_populates="permissions", lazy="noload")

