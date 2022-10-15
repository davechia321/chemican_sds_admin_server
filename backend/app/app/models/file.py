from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Column, Date, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.db.base_class import Base

if TYPE_CHECKING:
    from .company import Company  # noqa: F401
    from .sds import Sds  # noqa: F401


class File(Base):
    uuid = Column(String, primary_key=True, index=True, nullable=False)
    name = Column(String, index=True)
    timestamp = Column(Integer, nullable=False)
    company_id = Column(String, ForeignKey("company.uuid"))
    company = relationship("Company", back_populates="files")
    sds = relationship("Sds", back_populates="file", uselist=False)
    published_at = Column(Date, default=None, nullable=True)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.now(),
        onupdate=datetime.now(),
        nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)
