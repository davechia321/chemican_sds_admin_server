from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr
from app.models.base_model import BaseModel


class BulkUploadJob(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "bulk_upload_job"

    id = Column(
        Integer,
        Sequence("bulk_upload_job_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    folder_id = Column(String, index=True, unique=True)
    execute_admin_user_id = Column(String, ForeignKey("admin_user.uuid"))
    company_id = Column(String, ForeignKey("company.uuid"))
    upload_user_id = Column(String, ForeignKey("user.uuid"))
    department_id = Column(
        String, ForeignKey("department.uuid"), default=None, nullable=True
    )
    title = Column(String, default="")
    started_at = Column(DateTime, default=None, nullable=True)
    finished_at = Column(DateTime, default=None, nullable=True)
    deleted_at = Column(DateTime, default=None, nullable=True)

    admin_user = relationship(
        "AdminUser", back_populates="bulk_upload_jobs", uselist=False
    )
    company = relationship("Company", back_populates="bulk_upload_jobs", uselist=False)
    user = relationship("User", back_populates="bulk_upload_jobs", uselist=False)
    department = relationship(
        "Department", back_populates="bulk_upload_jobs", uselist=False
    )
    queues = relationship("BulkUploadQueue", back_populates="job")
