from datetime import datetime
from typing import Optional

from app.models.base_model import BaseModel
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp


class SdsSection8(BaseModel):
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

    def __init__(
        self,
        sds_id: str,
        skin_protection: str,
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.skin_protection = skin_protection
        self.deleted_at = deleted_at


class SdsSection8ACGIHCas(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section8_acgih_cas"

    id = Column(
        Integer,
        Sequence("sds_section8_acgih_cas_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
    sds_section8_acgih_material_id = Column(
        Integer, ForeignKey("sds_section8_acgih_material.id"), nullable=False
    )
    cas_number = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    material = relationship(
        "SdsSection8ACGIHMaterial", back_populates="cas_list", lazy="noload"
    )


class SdsSection8ACGIHMaterial(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section8_acgih_material"

    id = Column(
        Integer,
        Sequence("sds_section8_acgih_material_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
    sds_section8_acgih_id = Column(
        Integer, ForeignKey("sds_section8_acgih.id"), nullable=False
    )
    material_name = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_section8_acgih = relationship(
        "SdsSection8ACGIH", back_populates="material_list", lazy="noload"
    )
    cas_list = relationship(
        "SdsSection8ACGIHCas",
        back_populates="material",
        lazy="noload",
        primaryjoin="and_(SdsSection8ACGIHMaterial.id==SdsSection8ACGIHCas.sds_section8_acgih_material_id, SdsSection8ACGIHCas.deleted_at.is_(None))",  # noqa: E501
    )


class SdsSection8ACGIH(BaseModel):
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
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"), nullable=False)
    category_id = Column(Integer, ForeignKey("m_sds_section8_category.id"), server_default="0", nullable=False)
    concentration = Column(Float, server_default=None, nullable=True)
    concentration_note = Column(String, server_default="", nullable=False)
    concentration_unit = Column(String, server_default="", nullable=False)
    amount = Column(Float, server_default=None, nullable=True)
    amount_note = Column(String, server_default="", nullable=False)
    amount_unit = Column(String, server_default="", nullable=False)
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
    material_list = relationship(
        "SdsSection8ACGIHMaterial",
        back_populates="sds_section8_acgih",
        lazy="noload",
        primaryjoin="and_(SdsSection8ACGIH.id==SdsSection8ACGIHMaterial.sds_section8_acgih_id, SdsSection8ACGIHMaterial.deleted_at.is_(None))",  # noqa: E501
    )


class SdsSection8JSOHCas(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section8_jsoh_cas"

    id = Column(
        Integer,
        Sequence("sds_section8_jsoh_cas_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
    sds_section8_jsoh_material_id = Column(
        Integer, ForeignKey("sds_section8_jsoh_material.id"), nullable=False
    )
    cas_number = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    material = relationship(
        "SdsSection8JSOHMaterial", back_populates="cas_list", lazy="noload"
    )


class SdsSection8JSOHMaterial(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section8_jsoh_material"

    id = Column(
        Integer,
        Sequence("sds_section8_jsoh_material_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
    sds_section8_jsoh_id = Column(
        Integer, ForeignKey("sds_section8_jsoh.id"), nullable=False
    )
    material_name = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_section8_jsoh = relationship(
        "SdsSection8JSOH", back_populates="material_list", lazy="noload"
    )
    cas_list = relationship(
        "SdsSection8JSOHCas",
        back_populates="material",
        lazy="noload",
        primaryjoin="and_(SdsSection8JSOHMaterial.id==SdsSection8JSOHCas.sds_section8_jsoh_material_id, SdsSection8JSOHCas.deleted_at.is_(None))",  # noqa: E501
    )


class SdsSection8JSOH(BaseModel):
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
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"), nullable=False)
    category_concentration_id = Column(Integer, ForeignKey("m_sds_section8_category.id"), server_default="0", nullable=False)
    category_dust_id = Column(Integer, ForeignKey("m_sds_section8_category.id"), server_default="0", nullable=False)
    category_dust_respirable_id = Column(Integer, ForeignKey("m_sds_section8_category.id"), server_default="0", nullable=False)
    concentration = Column(Float, server_default=None, nullable=True)
    concentration_note = Column(String, server_default="", nullable=False)
    concentration_unit = Column(String, server_default="", nullable=False)
    amount = Column(Float, server_default=None, nullable=True)
    amount_note = Column(String, server_default="", nullable=False)
    amount_unit = Column(String, server_default="", nullable=False)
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
    material_list = relationship(
        "SdsSection8JSOHMaterial",
        back_populates="sds_section8_jsoh",
        lazy="noload",
        primaryjoin="and_(SdsSection8JSOH.id==SdsSection8JSOHMaterial.sds_section8_jsoh_id, SdsSection8JSOHMaterial.deleted_at.is_(None))",  # noqa: E501
    )


class SdsSection8DNELDMELCas(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section8_dnel_dmel_cas"

    id = Column(
        Integer,
        Sequence("sds_section8_dnel_dmel_cas_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
    sds_section8_dnel_dmel_material_id = Column(
        Integer, ForeignKey("sds_section8_dnel_dmel_material.id"), nullable=False
    )
    cas_number = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    material = relationship(
        "SdsSection8DNELDMELMaterial", back_populates="cas_list", lazy="noload"
    )


class SdsSection8DNELDMELMaterial(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section8_dnel_dmel_material"

    id = Column(
        Integer,
        Sequence("sds_section8_dnel_dmel_material_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
    sds_section8_dnel_dmel_id = Column(
        Integer, ForeignKey("sds_section8_dnel_dmel.id"), nullable=False
    )
    material_name = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_section8_dnel_dmel = relationship(
        "SdsSection8DNELDMEL", back_populates="material_list", lazy="noload"
    )
    cas_list = relationship(
        "SdsSection8DNELDMELCas",
        back_populates="material",
        lazy="noload",
        primaryjoin="and_(SdsSection8DNELDMELMaterial.id==SdsSection8DNELDMELCas.sds_section8_dnel_dmel_material_id, SdsSection8DNELDMELCas.deleted_at.is_(None))",  # noqa: E501
    )


class SdsSection8DNELDMEL(BaseModel):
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
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"), nullable=False)
    category_user_id = Column(Integer, ForeignKey("m_sds_section8_category.id"), server_default="0", nullable=False)
    category_term_id = Column(Integer, ForeignKey("m_sds_section8_category.id"), server_default="0", nullable=False)
    category_dust_route_id = Column(Integer, ForeignKey("m_sds_section8_category.id"), server_default="0", nullable=False)
    category_measurement_id = Column(Integer, ForeignKey("m_sds_section8_category.id"), server_default="0", nullable=False)
    concentration = Column(Float, server_default=None, nullable=True)
    concentration_note = Column(String, server_default="", nullable=False)
    concentration_unit = Column(String, server_default="", nullable=False)
    amount = Column(Float, server_default=None, nullable=True)
    amount_note = Column(String, server_default="", nullable=False)
    amount_unit = Column(String, server_default="", nullable=False)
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
    material_list = relationship(
        "SdsSection8DNELDMELMaterial",
        back_populates="sds_section8_dnel_dmel",
        lazy="noload",
        primaryjoin="and_(SdsSection8DNELDMEL.id==SdsSection8DNELDMELMaterial.sds_section8_dnel_dmel_id, SdsSection8DNELDMELMaterial.deleted_at.is_(None))",  # noqa: E501
    )
