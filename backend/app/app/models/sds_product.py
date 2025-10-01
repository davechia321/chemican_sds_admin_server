from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String, Text
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel


class SdsProduct(BaseModel):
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
    recommended_use = Column(Text, nullable=False, server_default="")
    restriction = Column(Text, nullable=False, server_default="")
    recommended_use_restriction = Column(Text, nullable=False, server_default="")
    sds_id = Column(String, ForeignKey("sds.uuid"))
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship("Sds", back_populates="sds_products", lazy="noload")
    sds_section1_manufacturers = relationship(
        "SdsSection1Manufacturer",
        back_populates="sds_product",
        uselist=True,
        cascade="all, delete-orphan",
        lazy="noload",
        primaryjoin="and_(SdsProduct.id==SdsSection1Manufacturer.sds_product_id, SdsSection1Manufacturer.deleted_at.is_(None))",  # noqa: E501
        order_by='SdsSection1Manufacturer.id.asc()'
    )
    sds_section1_importers = relationship(
        "SdsSection1Importer",
        back_populates="sds_product",
        uselist=True,
        cascade="all, delete-orphan",
        lazy="noload",
        primaryjoin="and_(SdsProduct.id==SdsSection1Importer.sds_product_id, SdsSection1Importer.deleted_at.is_(None))",
        order_by='SdsSection1Importer.id.asc()'
    )
    sds_section2_label = relationship(
        "SdsSection2Label",
        back_populates="sds_product",
        uselist=False,
        cascade="all, delete-orphan",
        lazy="noload",
        primaryjoin="and_(SdsProduct.id==SdsSection2Label.sds_product_id, SdsSection2Label.deleted_at.is_(None))",
    )
    sds_section2_list = relationship(
        "SdsSection2",
        back_populates="sds_product",
        uselist=True,
        cascade="all, delete-orphan",
        lazy="noload",
        primaryjoin="and_(SdsProduct.id==SdsSection2.sds_product_id, SdsSection2.deleted_at.is_(None))",
        order_by='SdsSection2.item_id.asc()'
    )
    sds_section3 = relationship(
        "SdsSection3",
        back_populates="sds_product",
        uselist=False,
        cascade="all, delete-orphan",
        lazy="noload",
        primaryjoin="and_(SdsProduct.id==SdsSection3.sds_product_id, SdsSection3.deleted_at.is_(None))",
    )
    sds_section8_jsoh_list = relationship(
        "SdsSection8JSOH",
        back_populates="sds_product",
        uselist=True,
        lazy="noload",
        primaryjoin="and_(SdsProduct.id==SdsSection8JSOH.sds_product_id, SdsSection8JSOH.deleted_at.is_(None))",
        order_by='SdsSection8JSOH.id.asc()'
    )
    sds_section8_dnel_dmel_list = relationship(
        "SdsSection8DNELDMEL",
        back_populates="sds_product",
        uselist=True,
        lazy="noload",
        primaryjoin="and_(SdsProduct.id==SdsSection8DNELDMEL.sds_product_id, SdsSection8DNELDMEL.deleted_at.is_(None))",
        order_by='SdsSection8DNELDMEL.id.asc()'
    )
    sds_section8_acgih_list = relationship(
        "SdsSection8ACGIH",
        back_populates="sds_product",
        uselist=True,
        lazy="noload",
        primaryjoin="and_(SdsProduct.id==SdsSection8ACGIH.sds_product_id, SdsSection8ACGIH.deleted_at.is_(None))",
        order_by='SdsSection8ACGIH.id.asc()'
    )
    sds_section9_list = relationship(
        "SdsSection9",
        back_populates="sds_product",
        uselist=True,
        cascade="all, delete-orphan",
        lazy="noload",
        primaryjoin="and_(SdsProduct.id==SdsSection9.sds_product_id, SdsSection9.deleted_at.is_(None))",
        order_by='SdsSection9.id.asc()'
    )
    sds_section9_flash_point_list = relationship(
        "SdsSection9FlashPoint",
        back_populates="sds_product",
        uselist=True,
        cascade="all, delete-orphan",
        lazy="noload",
        primaryjoin="and_(SdsProduct.id==SdsSection9FlashPoint.sds_product_id, SdsSection9FlashPoint.deleted_at.is_(None))",  # noqa
        order_by='SdsSection9FlashPoint.id.asc()'
    )
    sds_section9_boiling_point_list = relationship(
        "SdsSection9BoilingPoint",
        back_populates="sds_product",
        uselist=True,
        cascade="all, delete-orphan",
        lazy="noload",
        primaryjoin="and_(SdsProduct.id==SdsSection9BoilingPoint.sds_product_id, SdsSection9BoilingPoint.deleted_at.is_(None))",  # noqa
        order_by='SdsSection9BoilingPoint.id.asc()'
    )
    sds_section15_list = relationship(
        "SdsSection15",
        back_populates="sds_product",
        uselist=True,
        lazy="noload",
        primaryjoin="and_(SdsProduct.id==SdsSection15.sds_product_id, SdsSection15.deleted_at.is_(None))",
        order_by='SdsSection15.law_id.asc()'
    )
