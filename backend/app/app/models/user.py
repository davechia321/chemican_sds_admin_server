from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, String, Integer
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.constant.enum import RoleId
from app.db.base_class import Base

# from .assistant_log import AssistantLog  # noqa: F401
# from .m_role import MRole  # noqa: F401
# from .sds import Sds  # noqa: F401


class User(Base):
    uuid = Column(String, primary_key=True, index=True)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime, default=datetime.now(), onupdate=current_timestamp(), nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean(), default=True)
    company_id = Column(String, ForeignKey("company.uuid"))
    role_id = Column(Integer, ForeignKey("m_role.id"), default=f"{RoleId.DEFAULT}")
    company = relationship("Company", back_populates="users")
    sdses = relationship("Sds", back_populates="user")
    assistant_logs = relationship("AssistantLog", back_populates="user", uselist=True)
    assistant_log_cross_checks = relationship(
        "AssistantLogCrossCheck", back_populates="user", uselist=True
    )
    assistant_log_assort = relationship(
        "AssistantLogAssort", back_populates="user", uselist=False
    )
    assistant_log_section8_list = relationship(
        "AssistantLogSection8", back_populates="user", uselist=True
    )
