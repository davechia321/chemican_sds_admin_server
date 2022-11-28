from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Column, DateTime, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship

from app.db.base_class import Base

if TYPE_CHECKING:
    from .company import Company  # noqa: F401
    from .file import File  # noqa: F401


class Sds(Base):
    uuid = Column(String, primary_key=True, index=True, nullable=False)
    company_id = Column(String, ForeignKey("company.uuid"))
    file_id = Column(String, ForeignKey("file.uuid"))
    data = Column(JSONB, nullable=True, default=None)
    whole_text = Column(Text, nullable=False, default="")
    company_name = Column(String, nullable=False, default="")
    product_name = Column(String, nullable=False, default="")
    file = relationship("File", back_populates="sds", uselist=False)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.now(),
        onupdate=datetime.now(),
        nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)
