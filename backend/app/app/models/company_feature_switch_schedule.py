from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel


class CompanyFeatureSwitchSchedule(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "company_feature_switch_schedule"

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(String, ForeignKey("company.uuid"), index=True)
    next_active_feature_ids = Column(String, nullable=False)
    scheduled_at = Column(DateTime, nullable=False)
    completed_at = Column(DateTime, nullable=True)
    deleted_at = Column(DateTime, nullable=True)
    company = relationship("Company", back_populates="company_feature_switch_schedules", lazy="noload")
