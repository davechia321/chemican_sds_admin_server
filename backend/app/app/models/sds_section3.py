from app.models.base_model import BaseModel
from sqlalchemy import (Column, DateTime, Float, ForeignKey, Integer, Sequence,
                        String, Boolean, text)
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp


class SdsSection3Cas(BaseModel):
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
    sds_section3_material_id = Column(
        Integer, ForeignKey("sds_section3_material.id"))
    cas_number = Column(String, server_default="", nullable=False)
    created_at = Column(
        DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_section3_material = relationship(
        "SdsSection3Material", back_populates="cas_list", lazy="noload"
    )


class SdsSection3Material(BaseModel):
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
    parent_material_id = Column(Integer, ForeignKey("sds_section3_material.id"), nullable=True)
    material_name = Column(String, server_default="", nullable=False)
    concentration = Column(String, server_default="", nullable=False)
    encs_number = Column(String, server_default="", nullable=False)
    ishl_number = Column(String, server_default="", nullable=False)
    concentration_inequality_sign = Column(
        Integer, server_default="0", nullable=False)
    concentration_unit = Column(String, server_default="", nullable=False)
    concentration_min = Column(Float, server_default=None, nullable=True)
    concentration_max = Column(Float, server_default=None, nullable=True)
    is_stated = Column(Boolean, server_default='False', nullable=False)
    created_at = Column(
        DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_section3 = relationship(
        "SdsSection3", back_populates="material_list", uselist=False, lazy="noload"
    )
    cas_list = relationship(
        "SdsSection3Cas", back_populates="sds_section3_material", uselist=True, lazy="joined",
        primaryjoin="and_(SdsSection3Material.id==SdsSection3Cas.sds_section3_material_id, SdsSection3Cas.deleted_at.is_(None))",  # noqa: E501
    )
    
    # Self-referencing relationships for parent-child materials
    parent_material = relationship(
        "SdsSection3Material", 
        remote_side=[id], 
        back_populates="child_materials", 
        uselist=False, 
        lazy="noload"
    )
    child_materials = relationship(
        "SdsSection3Material", 
        back_populates="parent_material", 
        uselist=True, 
        lazy="joined",
        primaryjoin="and_(SdsSection3Material.id==foreign(SdsSection3Material.parent_material_id), SdsSection3Material.deleted_at.is_(None))",
        order_by='SdsSection3Material.id.asc()'
    )

class SdsSection3ImpurityMaterial(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section3_impurity_material"

    id = Column(
        Integer,
        Sequence("sds_section3_impurity_material_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_section3_id = Column(Integer, ForeignKey("sds_section3.id", ondelete="CASCADE"))
    parent_impurity_material_id = Column(Integer, ForeignKey("sds_section3_impurity_material.id"), nullable=True)
    material_name = Column(String, server_default="", nullable=False)
    concentration = Column(String, server_default="", nullable=False)
    encs_number = Column(String, server_default="", nullable=False)
    ishl_number = Column(String, server_default="", nullable=False)
    is_stated = Column(Boolean, server_default="", nullable=False)
    concentration_inequality_sign = Column(
        Integer, server_default="0", nullable=False)
    concentration_unit = Column(String, server_default="", nullable=False)
    concentration_min = Column(Float, server_default=None, nullable=True)
    concentration_max = Column(Float, server_default=None, nullable=True)
    created_at = Column(
        DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_section3 = relationship(
        "SdsSection3", back_populates="impurity_list", uselist=False, lazy="noload"
    )
    cas_list = relationship(
        "SdsSection3ImpurityCas", back_populates="sds_section3_impurity_material", uselist=True, lazy="joined",
        primaryjoin="and_(SdsSection3ImpurityMaterial.id==SdsSection3ImpurityCas.sds_section3_impurity_material_id, SdsSection3ImpurityCas.deleted_at.is_(None))",  # noqa: E501
        cascade="all, delete-orphan"
    )
    
    # Self-referencing relationships for parent-child impurity materials
    parent_impurity_material = relationship(
        "SdsSection3ImpurityMaterial", 
        remote_side=[id], 
        back_populates="child_impurity_materials", 
        uselist=False, 
        lazy="noload"
    )
    child_impurity_materials = relationship(
        "SdsSection3ImpurityMaterial", 
        back_populates="parent_impurity_material", 
        uselist=True, 
        lazy="joined",
        primaryjoin="and_(SdsSection3ImpurityMaterial.id==foreign(SdsSection3ImpurityMaterial.parent_impurity_material_id), SdsSection3ImpurityMaterial.deleted_at.is_(None))",
        order_by='SdsSection3ImpurityMaterial.id.asc()'
    )


class SdsSection3ImpurityCas(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section3_impurity_cas"

    id = Column(
        Integer,
        Sequence("sds_section3_impurity_cas_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_section3_impurity_material_id = Column(
        Integer, ForeignKey("sds_section3_impurity_material.id", ondelete="CASCADE"))
    cas_number = Column(String, server_default="", nullable=False)
    created_at = Column(
        DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_section3_impurity_material = relationship(
        "SdsSection3ImpurityMaterial", back_populates="cas_list", lazy="noload"
    )

class SdsSection3(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section3"

    id = Column(
        Integer,
        Sequence("sds_section3_material_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"))
    composition_id = Column(Integer, ForeignKey(
        "m_composition.id"), server_default="0", nullable=False)
    synonyms = Column(ARRAY(String), server_default="{}", nullable=False)
    aliases = Column(ARRAY(String), server_default="{}", nullable=False)
    chemical_properties = Column(ARRAY(String), server_default="{}", nullable=False)
    created_at = Column(
        DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_product = relationship(
        "SdsProduct", back_populates="sds_section3", lazy="noload"
    )
    material_list = relationship(
        "SdsSection3Material", back_populates="sds_section3", uselist=True, lazy="joined",
        primaryjoin="and_(SdsSection3.id==SdsSection3Material.sds_section3_id, SdsSection3Material.deleted_at.is_(None))",  # noqa: E501
        order_by='SdsSection3Material.id.asc()'
    )
    impurity_list = relationship(
        "SdsSection3ImpurityMaterial", back_populates="sds_section3", uselist=True, lazy="joined",
        primaryjoin="and_(SdsSection3.id==SdsSection3ImpurityMaterial.sds_section3_id, SdsSection3ImpurityMaterial.deleted_at.is_(None))",
        order_by='SdsSection3ImpurityMaterial.id.asc()',
        cascade="all, delete-orphan"
    )
