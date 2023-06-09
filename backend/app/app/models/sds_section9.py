from typing import Optional

from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.db.base_class import Base


class SdsSection9(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_section9"

    id = Column(
        Integer,
        Sequence("sds_section9_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"))
    condition = Column(String, server_default="", nullable=False)
    flash_point = Column(String, server_default="", nullable=False)
    physical_condition = Column(String, server_default="", nullable=False)
    form = Column(String, server_default="", nullable=False)
    measurement_method = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship("Sds", back_populates="sds_section9_list", lazy="noload")
    sds_product = relationship(
        "SdsProduct", back_populates="sds_section9_list", lazy="noload"
    )

    def __init__(
        self,
        sds_id: str,
        sds_product_id: int,
        condition: str,
        flash_point: str,
        physical_condition: str,
        form: str,
        measurement_method: str,
        deleted_at: Optional[str] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_product_id = sds_product_id
        self.condition = condition
        self.flash_point = flash_point
        self.physical_condition = physical_condition
        self.form = form
        self.measurement_method = measurement_method
        self.deleted_at = deleted_at
