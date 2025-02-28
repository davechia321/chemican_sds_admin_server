from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class UsedUserToken(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "used_user_token"

    id = Column(String, primary_key=True, nullable=False, index=True)
    user_id = Column(String, ForeignKey("user.uuid"), nullable=False)
    company_id = Column(String, ForeignKey("company.uuid"), nullable=False)
    type = Column(Integer, server_default="0", nullable=False)
    expired_at = Column(DateTime, nullable=True)

    user = relationship("User", back_populates="used_user_tokens", lazy="noload")
    company = relationship("Company", back_populates="used_user_tokens", lazy="noload")


