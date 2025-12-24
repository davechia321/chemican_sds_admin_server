from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr
from app.models.base_model import BaseModel


class CompanyPeriodicExportLog(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "company_periodic_export_log"

    id = Column(
        Integer,
        Sequence("company_periodic_export_log_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    company_periodic_export_setting_id = Column(Integer, ForeignKey("company_periodic_export_setting.id"), nullable=False)
    company_id = Column(String, ForeignKey("company.uuid"), nullable=False)
    execute_at = Column(DateTime)
    error = Column(String)
    deleted_at = Column(DateTime)

    periodic_export_setting = relationship(
        "CompanyPeriodicExportSetting", back_populates="periodic_export_logs", uselist=False
    )
    company = relationship(
        "Company", back_populates="periodic_export_logs", uselist=False
    )
