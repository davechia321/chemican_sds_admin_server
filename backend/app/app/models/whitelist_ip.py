from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.db.base_class import Base


class WhitelistIp(Base):
    @declared_attr
    def __tablename__(cls):
        return "whitelist_ip"

    id = Column(
        Integer,
        Sequence("whitelist_ip_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    company_id = Column(String, ForeignKey("company.uuid"))
    ip_address = Column(String, nullable=False, default="")
    name = Column(String, nullable=True, default="")
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.now(),
        onupdate=current_timestamp(),
        nullable=False,
    )

    company = relationship("Company", back_populates="whitelist_ips")
