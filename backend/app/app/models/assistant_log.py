from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class AssistantLog(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "assistant_log"

    id = Column(
        Integer,
        Sequence("assistant_log_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    user_id = Column(String, ForeignKey("admin_user.uuid"))
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds = relationship("Sds", back_populates="assistant_logs", uselist=False)
    user = relationship("AdminUser", back_populates="assistant_logs", uselist=False)
    started_at = Column(DateTime, default=None, nullable=True)
    ended_at = Column(DateTime, default=None, nullable=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
