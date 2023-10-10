from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel


class WhitelistIp(BaseModel):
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

    company = relationship("Company", back_populates="whitelist_ips")
