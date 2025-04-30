from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr
from app.models.base_model import BaseModel


class CompanyPeriodicExportSetting(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "company_periodic_export_setting"

    id = Column(
        Integer,
        Sequence("company_periodic_export_setting_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    company_id = Column(String, ForeignKey("company.uuid"), nullable=False)
    user_id = Column(String, ForeignKey("user.uuid"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(String)
    export_type = Column(String, nullable=False)
    export_file_format = Column(String, nullable=False)
    export_format = Column(String)
    export_character_code = Column(String)
    export_frequency = Column(String, nullable=False)
    export_date_pattern = Column(String)
    export_day_of_week = Column(String)
    export_time = Column(String, nullable=False)
    cc_user_ids = Column(Text)
    next_execute_at = Column(DateTime)
    last_execute_at = Column(DateTime)
    deleted_at = Column(DateTime)

    company = relationship(
        "Company", back_populates="periodic_export_settings", uselist=False
    )
    user = relationship(
        "User", back_populates="company_periodic_export_settings", uselist=False
    )
    periodic_export_logs = relationship("CompanyPeriodicExportLog", back_populates="periodic_export_setting")
