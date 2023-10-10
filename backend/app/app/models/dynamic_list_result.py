from datetime import datetime

from app.constant.enum import PlanId
from app.db.base_class import Base
from app.models.m_plan import MPlan  # noqa
from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

# from .user import User  # noqa: F401
# from .sds import Sds  # noqa: F401


class DynamicListResult(Base):
    __tablename__ = "dynamic_list_result"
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
        Sequence("dynamic_list_result_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    dynamic_list_id = Column(
        Integer, ForeignKey("dynamic_list.id", ondelete="CASCADE"), nullable=False
    )
    sds_id = Column(String, ForeignKey("sds.uuid", ondelete="CASCADE"), nullable=False)
    company_id = Column(
        String, ForeignKey("company.uuid", ondelete="CASCADE"), nullable=False
    )

    sds = relationship("Sds", back_populates="dynamic_list_result")
