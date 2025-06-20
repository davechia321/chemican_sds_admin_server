from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, Sequence, String, Enum
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp
import enum

from app.models.base_model import BaseModel


class ApplicableStatus(enum.Enum):
    APPLICABLE = "APPLICABLE"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    UNCLEAR = "UNCLEAR"
    NOT_STATED = "NOT_STATED"


class SdsSection15Cas(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section15_cas"

    id = Column(
        Integer,
        Sequence("sds_section15_cas_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
    sds_section15_material_id = Column(
        Integer, ForeignKey("sds_section15_material.id"), nullable=False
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
        "SdsSection15Material", back_populates="cas_list", lazy="noload"
    )


class SdsSection15Material(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section15_material"

    id = Column(
        Integer,
        Sequence("sds_section15_material_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
    sds_section15_id = Column(Integer, ForeignKey("sds_section15.id"), nullable=False)
    material_name = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_section15 = relationship(
        "SdsSection15", back_populates="material_list", lazy="noload"
    )
    cas_list = relationship(
        "SdsSection15Cas",
        back_populates="material",
        lazy="noload",
        primaryjoin="and_(SdsSection15Material.id==SdsSection15Cas.sds_section15_material_id, SdsSection15Cas.deleted_at.is_(None))",  # noqa: E501
    )


class SdsSection15(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section15"

    id = Column(
        Integer,
        Sequence("sds_section15_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"))
    law_id = Column(
        Integer,
        ForeignKey("m_law.id"),
        server_default="0",
        nullable=False,
    )
    regulation1_id = Column(
        Integer,
        ForeignKey("m_regulation.id"),
        server_default="0",
        nullable=False,
    )
    regulation2_id = Column(
        Integer,
        ForeignKey("m_regulation.id"),
        server_default="0",
        nullable=False,
    )
    regulation3_id = Column(
        Integer,
        ForeignKey("m_regulation.id"),
        server_default="0",
        nullable=False,
    )
    regulation4_id = Column(
        Integer,
        ForeignKey("m_regulation.id"),
        server_default="0",
        nullable=False,
    )
    regulation5_id = Column(
        Integer,
        ForeignKey("m_regulation.id"),
        server_default="0",
        nullable=False,
    )
    applicable = Column(Enum(ApplicableStatus, name="applicable_status_enum"), 
                        server_default="NOT_APPLICABLE", 
                        nullable=False)
    text = Column(String, server_default="", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_product = relationship(
        "SdsProduct", back_populates="sds_section15_list", lazy="noload"
    )
    material_list = relationship(
        "SdsSection15Material",
        back_populates="sds_section15",
        lazy="noload",
        primaryjoin="and_(SdsSection15.id==SdsSection15Material.sds_section15_id, SdsSection15Material.deleted_at.is_(None))",  # noqa: E501
    )
