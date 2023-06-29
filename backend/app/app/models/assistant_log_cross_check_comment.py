from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship

from app.db.base_class import Base

# from .user import User  # noqa: F401
# from .sds import Sds  # noqa: F401


class AssistantLogCrossCheckComment(Base):
    @declared_attr
    def __tablename__(cls):
        return "assistant_log_cross_check_comment"

    id = Column(
        Integer,
        Sequence("assistant_log_cross_check_comment_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    user_id = Column(String, ForeignKey("user.uuid"))
    user = relationship("User", back_populates="assistant_log_cross_check_comment", uselist=False)
    sds_id = Column(String, ForeignKey("sds.uuid"))
    assistant_log_cross_check_id = Column(Integer, ForeignKey("assistant_log_cross_check.id"))
    assistant_log_cross_checks = relationship(
        "AssistantLogCrossCheck", back_populates="assistant_log_cross_check_comment", uselist=True
    )
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    comment = Column(String, default="", nullable=False)
