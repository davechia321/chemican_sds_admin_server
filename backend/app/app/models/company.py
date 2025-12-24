from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.ext.hybrid import hybrid_property

from app.constant.enum import PlanId, AttachmentLimitId, CountryCode
from app.models.base_model import BaseModel
from sqlalchemy.dialects.postgresql import JSONB


class Company(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "company"

    deleted_at = Column(DateTime, default=None, nullable=True)
    uuid = Column(String, primary_key=True, index=True)
    name = Column(String, index=True)
    phone = Column(String, default=None)
    customer_id = Column(String, index=True)
    next_paid_at = Column(DateTime)
    renewed_at = Column(DateTime, default=None)
    subscribed_at = Column(DateTime, default=None)
    country_code = Column(
        "country_code",
        String(2),
        default=f"{CountryCode.JP.value}"
    )
    plan_id = Column(
        "plan_id", Integer, ForeignKey("m_plan.id"), default=f"{PlanId.FREE}"
    )
    attachment_limit_id = Column(
        "attachment_limit_id", Integer, ForeignKey("m_attachment_limit.id"), default=f"{AttachmentLimitId.LIMIT_1}"
    )
    subscription_id = Column("subscription_id", String, default="")
    users = relationship("User", back_populates="company")
    admin_users = relationship("AdminUser", back_populates="company")
    sdses = relationship("Sds", back_populates="company")
    whitelist_ips = relationship("WhitelistIp", back_populates="company")
    company_plan_schedules = relationship(
        "CompanyPlanSchedule", back_populates="company"
    )
    company_active_features = relationship(
        "MCompanyFeature",
        secondary="company_active_feature",
        back_populates="companies",
        uselist=True,
        lazy="noload"
    )
    enforce_2fa = relationship(
        "CompanyFeatureEnforce2FA", back_populates="company", uselist=False, lazy="noload"
    )
    company_feature_switch_schedules = relationship(
        "CompanyFeatureSwitchSchedule", back_populates="company", lazy="noload"
    )
    bulk_upload_jobs = relationship("BulkUploadJob", back_populates="company")
    periodic_export_logs = relationship("CompanyPeriodicExportLog", back_populates="company", lazy="noload")
    periodic_export_settings = relationship("CompanyPeriodicExportSetting", back_populates="company", lazy="noload")
    used_user_tokens = relationship("UsedUserToken", back_populates="company", uselist=True, lazy="noload")
    sds_revision_copy_fields = Column(JSONB, nullable=False, default=lambda: {})
    saml_connections = relationship("CompanySamlConnection", back_populates="company", uselist=True, lazy="noload")
    custom_export_formats = relationship("CompanyCustomExportFormat", back_populates="company", uselist=True, lazy="noload")

    @hybrid_property
    def oldest_user(self):
        """最古のユーザーを取得"""
        if not self.users:
            return None
        active_users = [u for u in self.users if u.deleted_at is None]
        return min(active_users, key=lambda u: u.created_at, default=None)

    @hybrid_property
    def contact_name(self):
        """契約担当者（最古のユーザー）のフルネームを取得"""
        user = self.oldest_user
        if not user:
            return None
        return f"{user.first_name} {user.last_name}"

    @hybrid_property
    def contact_email(self):
        """契約担当者（最古のユーザー）のメールアドレスを取得"""
        user = self.oldest_user
        if not user:
            return None
        return user.email
