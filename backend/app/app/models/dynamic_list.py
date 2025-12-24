from datetime import datetime

from app.models.base_model import BaseModel
from sqlalchemy import ARRAY, Column, DateTime, ForeignKey, Integer, String, Boolean
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp
from sqlalchemy.ext.declarative import declared_attr


class DynamicList(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list"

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
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    name = Column(String, index=True)
    description = Column(String, index=True)
    created_by = Column(String, index=True)
    query = Column(String)
    is_query_ready = Column(Boolean)
    suspended_at = Column(DateTime, nullable=True)
    highlight = Column(JSONB, nullable=True)
    last_count = Column(Integer, default=0)
    law_ids = Column(ARRAY(Integer), nullable=True)
    regulation_ids = Column(ARRAY(Integer), nullable=True)
    dbt_types = Column(ARRAY(String), nullable=True)
    link = Column(String, nullable=True)
    company_id = Column(
        String, ForeignKey("company.uuid", ondelete="CASCADE"), nullable=False
    )
    dynamic_list_template_id = Column(
        Integer, ForeignKey("dynamic_list_template.id", ondelete="SET NULL"), nullable=True
    )
    company = relationship("Company")
    template = relationship("DynamicListTemplate")
