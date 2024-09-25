from sqlalchemy import Boolean, Column, Integer, DateTime, String, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel


class UserRecoveryCode(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "user_recovery_code"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("user.uuid"))
    hashed_recovery_code = Column(String, nullable=False)
    is_used = Column(Boolean(), default=False)
    deleted_at = Column(DateTime, default=None, nullable=True)
