from app.constant.enum import RoleId
from app.models import Sds
from app.models.base_model import BaseModel
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship


class User(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "user"

    uuid = Column(String, primary_key=True, index=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
    first_name = Column(String, index=True)
    last_name = Column(String, index=True)
    middle_name = Column(String, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    # TODO: 正規化完了後に削除
    department = Column(String, nullable=False)
    position = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean(), default=True)
    company_id = Column(String, ForeignKey("company.uuid"))
    role_id = Column(Integer, ForeignKey("m_role.id"), default=f"{RoleId.USER_VIEWER}")
    role = relationship("MRole", back_populates="users", lazy="noload")
    company = relationship("Company", back_populates="users")
    departments = relationship(
        "Department",
        secondary="department_user",
        back_populates="users",
        uselist=True,
        order_by="Department.created_at.asc()",
        lazy="joined"
    )
    created_sdses = relationship("Sds", back_populates="created_user", foreign_keys=[Sds.created_by])
    updated_sdses = relationship("Sds", back_populates="updated_user", foreign_keys=[Sds.updated_by])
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
    assistant_log_reconfirmation = relationship(
        "AssistantLogReconfirmation", back_populates="user", uselist=True, lazy="noload"
    )
    user_reanalysis_comment = relationship(
        "UserReanalysisComment", back_populates="user", uselist=True, lazy="noload"
    )
