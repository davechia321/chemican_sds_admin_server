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


class AssistantLogAssort(Base):
    @declared_attr
    def __tablename__(cls):
        return "assistant_log_assort"

    id = Column(
        Integer,
        Sequence("assistant_log_assort_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    user_id = Column(String, ForeignKey("user.uuid"))
    user = relationship("User", back_populates="assistant_log_assort", uselist=False)
    sds_id = Column(String, ForeignKey("sds.uuid"))
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    comment = Column(String, default="", nullable=False)
