from typing import Optional

from app.db.base_class import Base
from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp


class SdsSection8(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_section8"

    id = Column(
        Integer,
        Sequence("sds_section8_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"), nullable=True)
    skin_protection = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship("Sds", back_populates="sds_section8_list", lazy="noload")
    sds_product = relationship(
        "SdsProduct", back_populates="sds_section8_list", lazy="noload"
    )

    def __init__(
        self,
        sds_id: str,
        sds_product_id: Optional[int],
        skin_protection: str,
        deleted_at: Optional[str] = None,
    ):
        self.sds_id = sds_id
        self.sds_product_id = sds_product_id
        self.skin_protection = skin_protection
        self.deleted_at = deleted_at


class SdsSection8ACGIH(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_section8_acgih"

    id = Column(
        Integer,
        Sequence("sds_section8_acgih_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"), nullable=True)
    category = Column(String, server_default="", nullable=False)
    ppm = Column(String, server_default="", nullable=False)
    amount = Column(String, server_default="", nullable=False)
    other = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship("Sds", back_populates="sds_section8_acgih_list", lazy="noload")
    sds_product = relationship(
        "SdsProduct", back_populates="sds_section8_acgih_list", lazy="noload"
    )

    def __init__(
        self,
        sds_id: str,
        sds_product_id: Optional[int],
        category: str,
        ppm: str,
        amount: str,
        other: str,
        deleted_at: Optional[str] = None,
    ):
        self.sds_id = sds_id
        self.sds_product_id = sds_product_id
        self.category = category
        self.ppm = ppm
        self.amount = amount
        self.other = other
        self.deleted_at = deleted_at


class SdsSection8JSOH(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_section8_jsoh"

    id = Column(
        Integer,
        Sequence("sds_section8_jsoh_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"), nullable=True)
    category_concentration = Column(String, server_default="", nullable=False)
    category_dust = Column(String, server_default="", nullable=False)
    category_dust_respirable = Column(String, server_default="", nullable=False)
    ppm = Column(String, server_default="", nullable=False)
    amount = Column(String, server_default="", nullable=False)
    other = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship("Sds", back_populates="sds_section8_jsoh_list", lazy="noload")
    sds_product = relationship(
        "SdsProduct", back_populates="sds_section8_jsoh_list", lazy="noload"
    )

    def __init__(
        self,
        sds_id: str,
        sds_product_id: Optional[int],
        category_concentration: str,
        category_dust: str,
        category_dust_respirable: str,
        ppm: str,
        amount: str,
        other: str,
        deleted_at: Optional[str] = None,
    ):
        self.sds_id = sds_id
        self.sds_product_id = sds_product_id
        self.category_concentration = category_concentration
        self.category_dust = category_dust
        self.category_dust_respirable = category_dust_respirable
        self.ppm = ppm
        self.amount = amount
        self.other = other
        self.deleted_at = deleted_at


class SdsSection8DNELDMEL(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_section8_dnel_dmel"

    id = Column(
        Integer,
        Sequence("sds_section8_dnel_dmel_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"), nullable=True)
    category_user = Column(String, server_default="", nullable=False)
    category_term = Column(String, server_default="", nullable=False)
    category_dust_route = Column(String, server_default="", nullable=False)
    category_measurement = Column(String, server_default="", nullable=False)
    ppm = Column(String, server_default="", nullable=False)
    amount = Column(String, server_default="", nullable=False)
    other = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship(
        "Sds", back_populates="sds_section8_dnel_dmel_list", lazy="noload"
    )
    sds_product = relationship(
        "SdsProduct", back_populates="sds_section8_dnel_dmel_list", lazy="noload"
    )

    def __init__(
        self,
        sds_id: Optional[str],
        sds_product_id: Optional[int],
        category_user: str,
        category_term: str,
        category_dust_route: str,
        category_measurement: str,
        ppm: str,
        amount: str,
        other: str,
        deleted_at: Optional[str] = None,
    ):
        self.sds_id = sds_id
        self.sds_product_id = sds_product_id
        self.category_user = category_user
        self.category_term = category_term
        self.category_dust_route = category_dust_route
        self.category_measurement = category_measurement
        self.ppm = ppm
        self.amount = amount
        self.other = other
        self.deleted_at = deleted_at
