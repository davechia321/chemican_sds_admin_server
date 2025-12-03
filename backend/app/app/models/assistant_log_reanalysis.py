from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class AssistantLogReanalysis(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "assistant_log_reanalysis"

    id = Column(
        Integer,
        Sequence("assistant_log_reanalysis_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    user_id = Column(String, ForeignKey("admin_user.uuid"))
    sds_id = Column(String, ForeignKey("sds.uuid"))
    started_at = Column(DateTime, default=None, nullable=True)
    ended_at = Column(DateTime, default=None, nullable=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
    user = relationship(
        "AdminUser", back_populates="assistant_log_reanalysis", uselist=False
    )
    sds = relationship(
        "Sds", back_populates="assistant_log_reanalysis", uselist=False
    )

