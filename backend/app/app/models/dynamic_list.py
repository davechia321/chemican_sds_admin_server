from datetime import datetime

from app.constant.enum import PlanId
from app.db.base_class import Base
from app.models.m_plan import MPlan  # noqa
from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

# from .user import User  # noqa: F401
# from .sds import Sds  # noqa: F401


class DynamicList(Base):
    __tablename__ = "dynamic_list"
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.now(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)
    id = Column(
        Integer,
        Sequence("dynamic_list_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    name = Column(String, index=True)
    description = Column(String, index=True)
    created_by = Column(String, index=True)
    query = Column(String)
    highlight = Column(JSONB, nullable=True)
    last_count = Column(Integer, default=0)
    company_id = Column(
        String, ForeignKey("company.uuid", ondelete="CASCADE"), nullable=False
    )
    company = relationship("Company")
    
