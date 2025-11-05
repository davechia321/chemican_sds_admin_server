from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr
from app.models.base_model import BaseModel


class CompanyCustomExportFormat(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "company_custom_export_format"

    id = Column(
        Integer,
        Sequence("company_custom_export_format_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    company_id = Column(String, ForeignKey("company.uuid"), nullable=False)
    file_format = Column(String, nullable=False)
    export_format = Column(String, nullable=False)
    sort = Column(String, nullable=False)
    custom_format_key = Column(String, nullable=False)
    deleted_at = Column(DateTime)

    company = relationship("Company", back_populates="custom_export_formats", uselist=False)