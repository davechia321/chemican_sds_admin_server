from typing import List, Optional

from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String, Float
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.db.base_class import Base


class SdsSection3Cas(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_section3_cas"

    id = Column(
        Integer,
        Sequence("sds_section3_cas_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_section3_material_id = Column(Integer, ForeignKey("sds_section3_material.id"))
    cas_number = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_section3_material = relationship(
        "SdsSection3Material", back_populates="sds_section3_cas_list", lazy="noload"
    )

    def __init__(
        self,
        sds_id: str,
        sds_section3_material_id: int,
        cas_number: str,
        deleted_at: Optional[str] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_section3_material_id = sds_section3_material_id
        self.cas_number = cas_number
        self.deleted_at = deleted_at


class SdsSection3Material(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_section3_material"

    id = Column(
        Integer,
        Sequence("sds_section3_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_section3_id = Column(Integer, ForeignKey("sds_section3.id"))
    material_name = Column(String, server_default="", nullable=False)
    concentration = Column(String, server_default="", nullable=False)
    encs_number = Column(String, server_default="", nullable=False)
    ishl_number = Column(String, server_default="", nullable=False)
    concentration_inequarity_sign_min = Column(String, server_default="", nullable=False)
    concentration_inequarity_sign_max = Column(String, server_default="", nullable=False)
    concentration_unit = Column(String, server_default="", nullable=False)
    concentration_min = Column(Float, server_default=None, nullable=True)
    concentration_max = Column(Float, server_default=None, nullable=True)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship(
        "Sds", back_populates="material_list", uselist=True, lazy="noload"
    )
    sds_section3_cas_list = relationship(
        "SdsSection3Cas", back_populates="sds_section3_material", uselist=True, lazy="joined",
        primaryjoin="and_(SdsSection3Material.id==SdsSection3Cas.sds_section3_material_id, SdsSection3Cas.deleted_at.is_(None))",
    )

    def __init__(
        self,
        sds_id: str,
        sds_section3_id: int,
        material_name: str,
        concentration: str,
        encs_number: str,
        ishl_number: str,
        concentration_inequarity_sign_min: str,
        concentration_inequarity_sign_max: str,
        concentration_unit: str,
        concentration_min: Optional[float],
        concentration_max: Optional[float],
        sds_section3_cas_list: List[SdsSection3Cas],
        deleted_at: Optional[str] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_section3_id = sds_section3_id
        self.material_name = material_name
        self.concentration = concentration
        self.encs_number = encs_number
        self.ishl_number = ishl_number
        self.concentration_inequarity_sign_min = concentration_inequarity_sign_min
        self.concentration_inequarity_sign_max = concentration_inequarity_sign_max
        self.concentration_unit = concentration_unit
        self.concentration_min = concentration_min
        self.concentration_max = concentration_max
        self.sds_section3_cas_list = sds_section3_cas_list
        self.deleted_at = deleted_at


class SdsSection3(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_section3"

    id = Column(
        Integer,
        Sequence("sds_section3_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"))
    composition = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship(
        "Sds", back_populates="sds_section3_list", uselist=True, lazy="noload"
    )
    sds_product = relationship(
        "SdsProduct", back_populates="sds_section3_list", lazy="noload"
    )
    material_list = relationship(
        "SdsSection3Material", back_populates="sds_section3", uselist=True, lazy="joined",
        primaryjoin="and_(SdsSection3.id==SdsSection3Material.sds_section3_id, SdsSection3Material.deleted_at.is_(None))",  # noqa: E501
    )

    def __init__(
        self,
        sds_id: str,
        sds_product_id: int,
        composition: str,
        material_list: List[SdsSection3Material],
        deleted_at: Optional[str] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_product_id = sds_product_id
        self.composition = composition
        self.material_list = material_list
        self.deleted_at = deleted_at
