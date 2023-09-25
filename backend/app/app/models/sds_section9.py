from typing import Optional
from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String, Float
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.db.base_class import Base


class SdsSection9BoilingPoint(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_section9_boiling_point"

    id = Column(
        Integer,
        Sequence("sds_section9_boiling_point_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_section9_id = Column(Integer, ForeignKey("sds_section9.id"))
    boiling_point = Column(String, server_default="", nullable=False)
    boiling_point_unit = Column(String, server_default="", nullable=False)
    boiling_point_min = Column(Float, server_default=None, nullable=True)
    boiling_point_max = Column(Float, server_default=None, nullable=True)
    boiling_point_inequarity_sign_min = Column(String, server_default="", nullable=False)
    boiling_point_inequarity_sign_max = Column(String, server_default="", nullable=False)
    measurement_method = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_section9 = relationship(
        "SdsSection9", back_populates="boiling_point_list", lazy="noload", uselist=False
    )

    def __init__(
        self,
        sds_id: str,
        sds_section9_id: int,
        boiling_point: str,
        boiling_point_unit: str,
        boiling_point_min: Optional[float],
        boiling_point_max: Optional[float],
        boiling_point_inequarity_sign_min: str,
        boiling_point_inequarity_sign_max: str,
        measurement_method: str,
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_section9_id = sds_section9_id
        self.boiling_point = boiling_point
        self.boiling_point_unit = boiling_point_unit
        self.boiling_point_min = boiling_point_min
        self.boiling_point_max = boiling_point_max
        self.boiling_point_inequarity_sign_min = boiling_point_inequarity_sign_min
        self.boiling_point_inequarity_sign_max = boiling_point_inequarity_sign_max
        self.measurement_method = measurement_method
        self.deleted_at = deleted_at


class SdsSection9FlashPoint(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_section9_flash_point"

    id = Column(
        Integer,
        Sequence("sds_section9_flash_point_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_section9_id = Column(Integer, ForeignKey("sds_section9.id"))
    flash_point = Column(String, server_default="", nullable=False)
    flash_point_unit = Column(String, server_default="", nullable=False)
    flash_point_min = Column(Float, server_default=None, nullable=True)
    flash_point_max = Column(Float, server_default=None, nullable=True)
    flash_point_inequarity_sign_min = Column(String, server_default="", nullable=False)
    flash_point_inequarity_sign_max = Column(String, server_default="", nullable=False)
    measurement_method = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_section9 = relationship(
        "SdsSection9", back_populates="flash_point_list", lazy="noload", uselist=False
    )

    def __init__(
        self,
        sds_id: str,
        sds_section9_id: int,
        flash_point: str,
        flash_point_unit: str,
        flash_point_min: Optional[float],
        flash_point_max: Optional[float],
        flash_point_inequarity_sign_min: str,
        flash_point_inequarity_sign_max: str,
        measurement_method: str,
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_section9_id = sds_section9_id
        self.flash_point = flash_point
        self.flash_point_unit = flash_point_unit
        self.flash_point_min = flash_point_min
        self.flash_point_max = flash_point_max
        self.flash_point_inequarity_sign_min = flash_point_inequarity_sign_min
        self.flash_point_inequarity_sign_max = flash_point_inequarity_sign_max
        self.measurement_method = measurement_method
        self.deleted_at = deleted_at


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
    flash_point_list = relationship(
        "SdsSection9FlashPoint",
        back_populates="sds_section9",
        lazy="noload",
        uselist=True,
        primaryjoin="and_(SdsSection9.id==SdsSection9FlashPoint.sds_section9_id, SdsSection9FlashPoint.deleted_at.is_(None))",  # noqa: E501
    )
    boiling_point_list = relationship(
        "SdsSection9BoilingPoint",
        back_populates="sds_section9",
        lazy="noload",
        uselist=True,
        primaryjoin="and_(SdsSection9.id==SdsSection9BoilingPoint.sds_section9_id, SdsSection9BoilingPoint.deleted_at.is_(None))",  # noqa: E501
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
        flash_point_list: list[SdsSection9FlashPoint],
        boiling_point_list: list[SdsSection9BoilingPoint],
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
        self.flash_point_list = flash_point_list
        self.boiling_point_list = boiling_point_list
        self.deleted_at = deleted_at
