from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.db.base_class import Base


class MPlan(Base):
    __tablename__ = "m_plan"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.now(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)
    name = Column(String, index=True)
    companies = relationship("Company")
