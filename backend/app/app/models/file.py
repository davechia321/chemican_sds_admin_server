from datetime import date, datetime
from typing import Optional

from sqlalchemy import (
    Column,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    Sequence,
)
from sqlalchemy.orm import relationship

from app.constant.enum import StatusId
from app.db.base_class import Base

from .assistant_log import AssistantLog  # noqa: F401
from .user import User  # noqa: F401
from .company import Company  # noqa: F401
from .sds import Sds  # noqa: F401
from .m_status import MStatus  # noqa: F401


class File(Base):
    id = Column(Integer, Sequence("file_id_seq", start=1), autoincrement=True)
    uuid = Column(String, primary_key=True, index=True, nullable=False)
    name = Column(String, index=True)
    timestamp = Column(Integer, nullable=False)
    company_id = Column(String, ForeignKey("company.uuid"))
    user_id = Column(String, ForeignKey("user.uuid"))
    company = relationship("Company", back_populates="files")
    sds = relationship("Sds", back_populates="file", uselist=False)
    user = relationship("User", back_populates="files", uselist=False)
    assistant_logs = relationship("AssistantLog", back_populates="file", uselist=True)
    published_at = Column(Date, default=None, nullable=True)
    revised_at = Column(Date, default=None, nullable=True)
    status_id = Column(
        "status_id", Integer, ForeignKey("m_status.id"), default=f"{StatusId.DEFAULT}"
    )
    country = Column(String, nullable=True, default=None)
    note = Column(Text, nullable=False, default="")
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.now(),
        onupdate=datetime.now(),
        nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)

    def __init__(
        self,
        uuid: Optional[str] = None,
        company_id: Optional[str] = None,
        name: Optional[str] = None,
        timestamp: Optional[int] = None,
        file_id: Optional[str] = None,
        user_id: Optional[str] = None,
        data: Optional[str] = None,
        company_name: Optional[str] = None,
        status_id: Optional[int] = None,
        note: Optional[str] = None,
        country: Optional[str] = None,
        published_at: Optional[date] = None,
        revised_at: Optional[date] = None,
        deleted_at: Optional[datetime] = None,
        sds: Optional[Sds] = None,
    ):
        self.uuid = uuid
        self.company_id = company_id
        self.name = name
        self.timestamp = timestamp
        self.file_id = file_id
        self.user_id = user_id
        self.data = data
        self.company_name = company_name
        self.status_id = status_id
        self.note = note
        self.country = country
        self.published_at = published_at
        self.revised_at = revised_at
        self.deleted_at = deleted_at
        self.sds = sds
