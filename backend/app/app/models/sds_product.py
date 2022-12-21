from typing import List

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Sequence,
)
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.sql.functions import current_timestamp
from sqlalchemy.orm import relationship

from app.db.base_class import Base
from app.models.sds_section3 import SdsSection3


class SdsProduct(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_product"

    id = Column(
        Integer,
        Sequence("sds_product_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    name = Column(String, index=True)
    sds_id = Column(String, ForeignKey("sds.uuid"))
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship("Sds", back_populates="sds_products")
    sds_section3_list = relationship(
        "SdsSection3",
        back_populates="sds_product",
        uselist=True,
        cascade="all, delete-orphan",
    )

    def __init__(self, name: str, sds_id: str, sds_section3_list: List[SdsSection3]):
        self.name = name
        self.sds_id = sds_id
        self.sds_section3_list = sds_section3_list
