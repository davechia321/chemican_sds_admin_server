from datetime import datetime
from typing import List, Optional

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.db.base_class import Base


class SdsSection15Cas(Base):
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

    def __init__(
        self,
        sds_id: str,
        sds_section15_material_id: Optional[int],
        cas_number: str,
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_section15_material_id = sds_section15_material_id
        self.cas_number = cas_number
        self.deleted_at = deleted_at


class SdsSection15Material(Base):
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
        primaryjoin="and_(SdsSection15Material.id==SdsSection15Cas.sds_section15_material_id, SdsSection15Cas.deleted_at.is_(None))",
    )

    def __init__(
        self,
        sds_id: str,
        sds_section15_id: Optional[int],
        material_name: str,
        cas_list: List[SdsSection15Cas],
        deleted_at: Optional[datetime] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_section15_id = sds_section15_id
        self.material_name = material_name
        self.cas_list = cas_list
        self.deleted_at = deleted_at


class SdsSection15(Base):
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
    law = Column(String, server_default="", nullable=False)
    regulation1 = Column(String, server_default="", nullable=False)
    regulation2 = Column(String, server_default="", nullable=False)
    regulation3 = Column(String, server_default="", nullable=False)
    regulation4 = Column(String, server_default="", nullable=False)
    regulation5 = Column(String, server_default="", nullable=False)
    applicable = Column(Boolean, server_default="False", nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship("Sds", back_populates="sds_section15_list", lazy="noload")
    sds_product = relationship(
        "SdsProduct", back_populates="sds_section15_list", lazy="noload"
    )
    material_list = relationship(
        "SdsSection15Material",
        back_populates="sds_section15",
        lazy="noload",
        primaryjoin="and_(SdsSection15.id==SdsSection15Material.sds_section15_id, SdsSection15Material.deleted_at.is_(None))",
    )

    def __init__(
        self,
        sds_id: str,
        sds_product_id: int,
        law: str,
        regulation1: str,
        regulation2: str,
        regulation3: str,
        regulation4: str,
        regulation5: str,
        applicable: bool,
        material_list: List[SdsSection15Material] = None,
        deleted_at: Optional[str] = None,
        id: Optional[int] = None,
    ):
        self.id = id
        self.sds_id = sds_id
        self.sds_product_id = sds_product_id
        self.law = law
        self.regulation1 = regulation1
        self.regulation2 = regulation2
        self.regulation3 = regulation3
        self.regulation4 = regulation4
        self.regulation5 = regulation5
        self.applicable = applicable
        self.material_list = material_list if material_list is not None else []
        self.deleted_at = deleted_at
