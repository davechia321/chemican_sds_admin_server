from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel


class MRole(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "m_role"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True)
    users = relationship("User")
    admin_users = relationship("AdminUser")
    permissions = relationship("MPermission", secondary="role_permission", back_populates="roles", lazy="noload")
