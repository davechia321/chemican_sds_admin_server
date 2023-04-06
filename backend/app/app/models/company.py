from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.constant.enum import PlanId
from app.db.base_class import Base
from app.models.m_plan import MPlan  # noqa

# from .user import User  # noqa: F401
# from .sds import Sds  # noqa: F401


class Company(Base):
    __tablename__ = "company"
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.now(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)
    uuid = Column(String, primary_key=True, index=True)
    name = Column(String, index=True)
    phone = Column(String, default=None)
    customer_id = Column(String, index=True)
    next_paid_at = Column(DateTime)
    renewed_at = Column(DateTime, default=None)
    subscribed_at = Column(DateTime, default=None)
    plan_id = Column(
        "plan_id", Integer, ForeignKey("m_plan.id"), default=f"{PlanId.FREE}"
    )
    subscription_id = Column("subscription_id", String, default="")
    users = relationship("User", back_populates="company")
    sdses = relationship("Sds", back_populates="company")
    whitelist_ips = relationship("WhitelistIp", back_populates="company")
