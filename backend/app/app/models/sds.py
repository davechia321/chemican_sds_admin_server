from datetime import date, datetime
from typing import Optional, List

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
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship

from app.constant.enum import StatusId
from app.db.base_class import Base

from app.models.sds_product import SdsProduct
from app.models.sds_section2_label import SdsSection2Label

# from .company import Company  # noqa: F401
# from .user import User  # noqa: F401


class Sds(Base):
    id = Column(Integer, Sequence("sds_id_seq", start=1), autoincrement=True)
    uuid = Column(String, primary_key=True, index=True, nullable=False)
    company_id = Column(String, ForeignKey("company.uuid"))
    name = Column(String, index=True)
    timestamp = Column(Integer, nullable=False)
    updated_by = Column(String, ForeignKey("user.uuid"))
    data = Column(JSONB, nullable=True, default=None)
    company_name = Column(String, nullable=False, default="")
    status_id = Column(
        "status_id", Integer, ForeignKey("m_status.id"), default=f"{StatusId.DEFAULT}"
    )
    note = Column(Text, nullable=False, default="")
    published_at = Column(Date, default=None, nullable=True)
    revised_at = Column(Date, default=None, nullable=True)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.now(),
        onupdate=datetime.now(),
        nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)

    company = relationship("Company", back_populates="sdses")
    user = relationship("User", back_populates="sdses", uselist=False)
    assistant_logs = relationship("AssistantLog", back_populates="sds", uselist=True)
    sds_products = relationship(
        "SdsProduct", back_populates="sds", uselist=True, lazy="joined"
    )
    sds_section2_label = relationship(
        "SdsSection2Label", back_populates="sds", uselist=False, lazy="joined"
    )

    def __init__(
        self,
        uuid: Optional[str] = None,
        company_id: Optional[str] = None,
        name: Optional[str] = None,
        timestamp: Optional[int] = None,
        updated_by: Optional[str] = None,
        data: Optional[str] = None,
        company_name: Optional[str] = None,
        status_id: Optional[int] = None,
        note: Optional[str] = None,
        published_at: Optional[date] = None,
        revised_at: Optional[date] = None,
        deleted_at: Optional[datetime] = None,
        sds_products: List[SdsProduct] = [],
        sds_section2_label: Optional[SdsSection2Label] = None,
    ):
        self.uuid = uuid
        self.company_id = company_id
        self.name = name
        self.timestamp = timestamp
        self.updated_by = updated_by
        self.data = data
        self.company_name = company_name
        self.status_id = status_id
        self.note = note
        self.published_at = published_at
        self.revised_at = revised_at
        self.deleted_at = deleted_at
        self.sds_products = sds_products
        self.sds_section2_label = sds_section2_label
