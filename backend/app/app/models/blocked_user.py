from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from app.models.base_model import BaseModel


class BlockedUser(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "blocked_user"

    user_id = Column(String, ForeignKey("user.uuid"), primary_key=True, index=True)
    block_type = Column(Integer, nullable=False)
    reason = Column(String, server_default="", nullable=False)
    expired_at = Column(DateTime, nullable=True)
    users = relationship("User", back_populates="blocked", lazy="noload")

    def is_tighter_constraint(self, block_type) -> bool:
        return self.block_type >= block_type
