from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.db.base_class import Base


class AssistantLogCrossCheck(Base):
    @declared_attr
    def __tablename__(cls):
        return "assistant_log_cross_check"

    id = Column(
        Integer,
        Sequence("assistant_log_cross_check_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    user_id = Column(String, ForeignKey("user.uuid"))
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds = relationship(
        "Sds", back_populates="assistant_log_cross_checks", uselist=False
    )
    user = relationship(
        "User", back_populates="assistant_log_cross_checks", uselist=False
    )
    assistant_log_cross_check_comment = relationship(
        "AssistantLogCrossCheckComment", back_populates="assistant_log_cross_checks", uselist=False
    )
    started_at = Column(DateTime, default=None, nullable=True)
    ended_at = Column(DateTime, default=None, nullable=True)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime, default=datetime.now(), onupdate=current_timestamp(), nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)
