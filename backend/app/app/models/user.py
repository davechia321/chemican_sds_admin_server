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
    position = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean(), default=True)
    is_subscribe = Column(Boolean(), default=True)
    tfa_phone_number = Column(String, nullable=True)
    company_id = Column(String, ForeignKey("company.uuid"))
    role_id = Column(Integer, ForeignKey("m_role.id"), default=f"{RoleId.USER_VIEWER}")
    locale = Column(String, nullable=False, default="ja-JP")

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
    user_reanalysis_comment = relationship(
        "UserReanalysisComment", back_populates="user", uselist=True, lazy="noload"
    )
    bulk_upload_jobs = relationship("BulkUploadJob", back_populates="user")
    blocked = relationship("BlockedUser", back_populates="users", uselist=False, lazy="noload")
    company_periodic_export_settings = relationship("CompanyPeriodicExportSetting", back_populates="user")
    used_user_tokens = relationship("UsedUserToken", back_populates="user", uselist=True, lazy="noload")
    search_criteria = relationship("UserSearchCriteria", back_populates="user", uselist=True, lazy="noload")
