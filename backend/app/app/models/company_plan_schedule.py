from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel


class CompanyPlanSchedule(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "company_plan_schedule"

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(String, ForeignKey("company.uuid"), index=True)
    next_plan_id = Column(Integer, ForeignKey("m_plan.id"))
    next_attachment_limit_id = Column(Integer, ForeignKey("m_attachment_limit.id"))
    scheduled_at = Column(DateTime)
    migrate_sds = Column(Boolean, nullable=True)
    migrate_user = Column(Boolean, nullable=True)
    convert_company_uuids = Column(String, nullable=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
    company = relationship("Company", back_populates="company_plan_schedules")