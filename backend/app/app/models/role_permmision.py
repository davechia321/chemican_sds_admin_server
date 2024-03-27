from sqlalchemy import Column, Integer, ForeignKey, String
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel


class RolePermission(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "role_permission"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    role_id = Column(Integer, ForeignKey("m_role.id"), nullable=False)
    permission_id = Column(String, ForeignKey("m_permission.id"), nullable=False)
