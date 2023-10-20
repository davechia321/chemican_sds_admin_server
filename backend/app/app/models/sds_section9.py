from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String, Float
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel


class SdsSection9BoilingPoint(BaseModel):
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


class SdsSection9FlashPoint(BaseModel):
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


class SdsSection9(BaseModel):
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
