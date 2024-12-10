from sqlalchemy import Column, DateTime, String, ForeignKey
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class Department(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "department"

    uuid = Column(String, primary_key=True, index=True)
    company_id = Column(String, ForeignKey("company.uuid"), nullable=False)
    name = Column(String, index=True, nullable=False)
    deleted_at = Column(DateTime, default=None, nullable=True)

    users = relationship("User", secondary="department_user", back_populates="departments", uselist=True, lazy="noload")
    sdses = relationship("Sds", secondary="sds_department", back_populates="departments", uselist=True, lazy="noload")
    bulk_upload_jobs = relationship("BulkUploadJob", back_populates="department")
