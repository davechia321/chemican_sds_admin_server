from typing import Optional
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


class AssistantLogSection8(Base):
    @declared_attr
    def __tablename__(cls):
        return "assistant_log_section8"

    id = Column(
        Integer,
        Sequence("assistant_log_section8_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    user_id = Column(String, ForeignKey("user.uuid"))
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds = relationship(
        "Sds", back_populates="assistant_log_section8_list", uselist=False
    )
    user = relationship(
        "User", back_populates="assistant_log_section8_list", uselist=False
    )
    started_at = Column(DateTime, default=None, nullable=True)
    ended_at = Column(DateTime, default=None, nullable=True)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime, default=datetime.now(), onupdate=current_timestamp(), nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)

    def __init__(
        self,
        sds_id: str = "",
        user_id: str = "",
        started_at: Optional[datetime] = None,
        ended_at: Optional[datetime] = None,
        deleted_at: Optional[datetime] = None,
    ):
        self.sds_id = sds_id
        self.user_id = user_id
        self.started_at = started_at
        self.ended_at = ended_at
        self.deleted_at = deleted_at
