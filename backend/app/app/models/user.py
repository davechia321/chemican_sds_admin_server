from datetime import datetime
from typing import Optional

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.constant.enum import RoleId
from app.db.base_class import Base

# from .assistant_log import AssistantLog  # noqa: F401
# from .m_role import MRole  # noqa: F401
# from .sds import Sds  # noqa: F401


class User(Base):
    @declared_attr
    def __tablename__(cls):
        return "user"

    uuid = Column(String, primary_key=True, index=True)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime, default=datetime.now(), onupdate=current_timestamp(), nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)
    first_name = Column(String, index=True)
    last_name = Column(String, index=True)
    middle_name = Column(String, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    department = Column(String, nullable=False)
    position = Column(String, nullable=False)
    phone = Column(String, nullable=False)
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
    assistant_log_cross_check_comment = relationship(
        "AssistantLogCrossCheckComment", back_populates="user", uselist=True
    )
    assistant_log_assort = relationship(
        "AssistantLogAssort", back_populates="user", uselist=False
    )
    assistant_log_section8_list = relationship(
        "AssistantLogSection8", back_populates="user", uselist=True
    )

    def __init__(
        self,
        uuid: str,
        first_name: str,
        last_name: str,
        middle_name: str,
        email: str,
        department: str,
        position: str,
        phone: str,
        is_active: bool,
        company_id: str,
        role_id: int,
        hashed_password: Optional[str] = "",
        deleted_at: Optional[str] = None,
    ):
        self.uuid = uuid
        self.first_name = first_name
        self.last_name = last_name
        self.middle_name = middle_name
        self.email = email
        self.department = department
        self.position = position
        self.phone = phone
        self.is_active = is_active
        self.company_id = company_id
        self.role_id = role_id
        self.hashed_password = hashed_password
        self.deleted_at = deleted_at
