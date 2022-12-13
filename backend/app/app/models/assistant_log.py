from datetime import datetime
from typing import TYPE_CHECKING, Optional

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Sequence,
)
from sqlalchemy.orm import relationship

from app.db.base_class import Base

if TYPE_CHECKING:
    from .user import User  # noqa: F401
    from .file import File  # noqa: F401


class AssistantLog(Base):
    __tablename__ = "assistant_log"
    id = Column(
        Integer,
        Sequence("assistant_log_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    user_id = Column(String, ForeignKey("user.uuid"))
    file_id = Column(String, ForeignKey("file.uuid"))
    file = relationship("File", back_populates="assistant_logs", uselist=False)
    user = relationship("User", back_populates="assistant_logs", uselist=False)
    started_at = Column(DateTime, default=None, nullable=True)
    ended_at = Column(DateTime, default=None, nullable=True)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.now(),
        onupdate=datetime.now(),
        nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)
