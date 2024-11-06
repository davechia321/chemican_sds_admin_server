from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr
from app.models.base_model import BaseModel


class BulkUploadQueue(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "bulk_upload_queue"

    id = Column(
        Integer,
        Sequence("bulk_upload_queue_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    job_id = Column(Integer, ForeignKey("bulk_upload_job.id"))
    file_id = Column(String, default="")
    file_name = Column(String, default="")
    file_size = Column(String, default="")
    status = Column(String, default="")
    result = Column(String, default=None, nullable=True)
    started_at = Column(DateTime, default=None, nullable=True)
    finished_at = Column(DateTime, default=None, nullable=True)
    deleted_at = Column(DateTime, default=None, nullable=True)

    job = relationship("BulkUploadJob", back_populates="queues", uselist=False)
