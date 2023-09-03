from datetime import datetime
from typing import List, Optional

from app.db.base_class import Base
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, Sequence, String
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


class SdsSection8ACGIHCas(Base):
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

    def __init__(
        self,
        sds_id: str,
        sds_section8_acgih_material_id: Optional[int],
        cas_number: str,
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_section8_acgih_material_id = sds_section8_acgih_material_id
        self.cas_number = cas_number
        self.deleted_at = deleted_at


class SdsSection8ACGIHMaterial(Base):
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

    def __init__(
        self,
        sds_id: str,
        sds_section8_acgih_id: Optional[int],
        material_name: str,
        cas_list: List[SdsSection8ACGIHCas],
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_section8_acgih_id = sds_section8_acgih_id
        self.material_name = material_name
        self.cas_list = cas_list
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
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"), nullable=False)
    category = Column(String, server_default="", nullable=False)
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

    def __init__(
        self,
        sds_id: str,
        sds_product_id: Optional[int],
        category: str,
        concentration: Optional[float],
        concentration_unit: str,
        concentration_note: str,
        amount: Optional[float],
        amount_unit: str,
        amount_note: str,
        other: str,
        material_list: List[SdsSection8ACGIHMaterial],
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_product_id = sds_product_id
        self.category = category
        self.concentration = concentration
        self.concentration_unit = concentration_unit
        self.concentration_note = concentration_note
        self.amount = amount
        self.amount_unit = amount_unit
        self.amount_note = amount_note
        self.other = other
        self.material_list = material_list
        self.deleted_at = deleted_at


class SdsSection8JSOHCas(Base):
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

    def __init__(
        self,
        sds_id: str,
        sds_section8_jsoh_material_id: Optional[int],
        cas_number: str,
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_section8_jsoh_material_id = sds_section8_jsoh_material_id
        self.cas_number = cas_number
        self.deleted_at = deleted_at


class SdsSection8JSOHMaterial(Base):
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

    def __init__(
        self,
        sds_id: str,
        sds_section8_jsoh_id: Optional[int],
        material_name: str,
        cas_list: List[SdsSection8JSOHCas],
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_section8_jsoh_id = sds_section8_jsoh_id
        self.material_name = material_name
        self.cas_list = cas_list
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
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"), nullable=False)
    category_concentration = Column(String, server_default="", nullable=False)
    category_dust = Column(String, server_default="", nullable=False)
    category_dust_respirable = Column(String, server_default="", nullable=False)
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

    def __init__(
        self,
        sds_id: str,
        sds_product_id: Optional[int],
        category_concentration: str,
        category_dust: str,
        category_dust_respirable: str,
        concentration: Optional[float],
        concentration_unit: str,
        concentration_note: str,
        amount: Optional[float],
        amount_unit: str,
        amount_note: str,
        other: str,
        material_list: List[SdsSection8JSOHMaterial],
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_product_id = sds_product_id
        self.category_concentration = category_concentration
        self.category_dust = category_dust
        self.category_dust_respirable = category_dust_respirable
        self.concentration = concentration
        self.concentration_unit = concentration_unit
        self.concentration_note = concentration_note
        self.amount = amount
        self.amount_unit = amount_unit
        self.amount_note = amount_note
        self.other = other
        self.material_list = material_list
        self.deleted_at = deleted_at


class SdsSection8DNELDMELCas(Base):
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

    def __init__(
        self,
        sds_id: str,
        sds_section8_dnel_dmel_material_id: Optional[int],
        cas_number: str,
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_section8_dnel_dmel_material_id = sds_section8_dnel_dmel_material_id
        self.cas_number = cas_number
        self.deleted_at = deleted_at


class SdsSection8DNELDMELMaterial(Base):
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

    def __init__(
        self,
        sds_id: str,
        sds_section8_dnel_dmel_id: Optional[int],
        material_name: str,
        cas_list: List[SdsSection8DNELDMELCas],
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_section8_dnel_dmel_id = sds_section8_dnel_dmel_id
        self.material_name = material_name
        self.cas_list = cas_list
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
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"), nullable=False)
    category_user = Column(String, server_default="", nullable=False)
    category_term = Column(String, server_default="", nullable=False)
    category_dust_route = Column(String, server_default="", nullable=False)
    category_measurement = Column(String, server_default="", nullable=False)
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

    def __init__(
        self,
        sds_id: Optional[str],
        sds_product_id: Optional[int],
        category_user: str,
        category_term: str,
        category_dust_route: str,
        category_measurement: str,
        concentration: Optional[float],
        concentration_unit: str,
        concentration_note: str,
        amount: Optional[float],
        amount_unit: str,
        amount_note: str,
        other: str,
        material_list: List[SdsSection8DNELDMELMaterial],
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_product_id = sds_product_id
        self.category_user = category_user
        self.category_term = category_term
        self.category_dust_route = category_dust_route
        self.category_measurement = category_measurement
        self.concentration = concentration
        self.concentration_unit = concentration_unit
        self.concentration_note = concentration_note
        self.amount = amount
        self.amount_unit = amount_unit
        self.amount_note = amount_note
        self.other = other
        self.material_list = material_list
        self.deleted_at = deleted_at
