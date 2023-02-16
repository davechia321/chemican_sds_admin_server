from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Sequence,
)
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.sql.functions import current_timestamp

from app.db.base_class import Base

# from .user import User  # noqa: F401
# from .sds import Sds  # noqa: F401


class AssistantLog(Base):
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
    user_id = Column(String, ForeignKey("user.uuid"))
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds = relationship("Sds", back_populates="assistant_logs", uselist=False)
    user = relationship("User", back_populates="assistant_logs", uselist=False)
    started_at = Column(DateTime, default=None, nullable=True)
    ended_at = Column(DateTime, default=None, nullable=True)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.now(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)
