from typing import TYPE_CHECKING

from sqlalchemy import Column, Integer, DateTime, String
from sqlalchemy.orm import relationship

from app.db.base_class import Base

if TYPE_CHECKING:
    from .user import User  # noqa: F401


class Company(Base):
    uuid = Column(String, primary_key=True, index=True)
    name = Column(String, index=True)
    customer_id = Column(String, index=True)
    next_paid_at = Column(DateTime)
    users = relationship("User", back_populates="company")
