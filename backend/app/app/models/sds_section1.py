from typing import Optional

from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.db.base_class import Base


class SdsSection1Manufacturer(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_section1_manufacturer"

    id = Column(
        Integer,
        Sequence("sds_section1_manufacturer_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"))
    name = Column(String, server_default="", nullable=False)
    address = Column(String, server_default="", nullable=False)
    phone = Column(String, server_default="", nullable=False)
    email = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship(
        "Sds", back_populates="sds_section1_manufacturers", uselist=True, lazy="noload"
    )
    sds_product = relationship(
        "SdsProduct", back_populates="sds_section1_manufacturers", lazy="noload"
    )

    def __init__(
        self,
        sds_id: str,
        sds_product_id: int,
        name: str,
        address: str,
        phone: str,
        email: str,
        deleted_at: Optional[str] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_product_id = sds_product_id
        self.name = name
        self.address = address
        self.phone = phone
        self.email = email
        self.deleted_at = deleted_at


class SdsSection1Importer(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_section1_importer"

    id = Column(
        Integer,
        Sequence("sds_section1_importer_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"))
    name = Column(String, server_default="", nullable=False)
    address = Column(String, server_default="", nullable=False)
    phone = Column(String, server_default="", nullable=False)
    email = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship(
        "Sds", back_populates="sds_section1_importers", uselist=True, lazy="noload"
    )
    sds_product = relationship(
        "SdsProduct", back_populates="sds_section1_importers", lazy="noload"
    )

    def __init__(
        self,
        sds_id: str,
        sds_product_id: int,
        name: str,
        address: str,
        phone: str,
        email: str,
        deleted_at: Optional[str] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_product_id = sds_product_id
        self.name = name
        self.address = address
        self.phone = phone
        self.email = email
        self.deleted_at = deleted_at
