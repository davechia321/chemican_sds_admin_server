from typing import List

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Sequence,
)
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.sql.functions import current_timestamp
from sqlalchemy.orm import relationship

from app.db.base_class import Base
from app.models.sds_section2_label import SdsSection2Label
from app.models.sds_section2_ghs import (
    SdsSection2Ghs,
    SdsSection2GhsReproductiveToxicity,
    SdsSection2GhsToxicityRepeatedExposure,
    SdsSection2GhsToxicitySingleExposure,
)
from app.models.sds_section3 import SdsSection3
from app.models.sds_section8 import (  # noqa
    SdsSection8JSOH,
    SdsSection8DNELDMEL,
    SdsSection8ACGIH,
)
from app.models.sds_section15 import SdsSection15
from app.models.sds_section9 import SdsSection9
from app.models.sds_section1 import SdsSection1Importer, SdsSection1Manufacturer


class SdsProduct(Base):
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
    )
    sds_section1_importers = relationship(
        "SdsSection1Importer",
        back_populates="sds_product",
        uselist=True,
        cascade="all, delete-orphan",
        lazy="noload",
    )
    sds_section2_label = relationship(
        "SdsSection2Label",
        back_populates="sds_product",
        uselist=False,
        cascade="all, delete-orphan",
        lazy="noload",
    )
    sds_section2_ghs = relationship(
        "SdsSection2Ghs",
        back_populates="sds_product",
        uselist=False,
        cascade="all, delete-orphan",
        lazy="noload",
    )
    sds_section2_ghs_reproductive_toxicities = relationship(
        "SdsSection2GhsReproductiveToxicity",
        back_populates="sds_product",
        uselist=True,
        lazy="noload",
    )
    sds_section2_ghs_toxicity_single_exposures = relationship(
        "SdsSection2GhsToxicitySingleExposure",
        back_populates="sds_product",
        uselist=True,
        lazy="noload",
    )
    sds_section2_ghs_toxicity_repeated_exposures = relationship(
        "SdsSection2GhsToxicityRepeatedExposure",
        back_populates="sds_product",
        uselist=True,
        lazy="noload",
    )
    sds_section3_list = relationship(
        "SdsSection3",
        back_populates="sds_product",
        uselist=True,
        cascade="all, delete-orphan",
        lazy="noload",
    )
    sds_section8_jsoh_list = relationship(
        "SdsSection8JSOH",
        back_populates="sds_product",
        uselist=True,
        lazy="noload",
    )
    sds_section8_dnel_dmel_list = relationship(
        "SdsSection8DNELDMEL",
        back_populates="sds_product",
        uselist=True,
        lazy="noload",
    )
    sds_section8_acgih_list = relationship(
        "SdsSection8ACGIH",
        back_populates="sds_product",
        uselist=True,
        lazy="noload",
    )
    sds_section9_list = relationship(
        "SdsSection9",
        back_populates="sds_product",
        uselist=True,
        cascade="all, delete-orphan",
        lazy="noload",
    )
    sds_section15_list = relationship(
        "SdsSection15",
        back_populates="sds_product",
        uselist=True,
        lazy="noload",
    )

    def __init__(
        self,
        name: str,
        sds_id: str,
        sds_section2_label: SdsSection2Label,
        sds_section2_ghs: SdsSection2Ghs,
        sds_section2_ghs_reproductive_toxicities: List[
            SdsSection2GhsReproductiveToxicity
        ] = [],
        sds_section2_ghs_toxicity_single_exposures: List[
            SdsSection2GhsToxicitySingleExposure
        ] = [],
        sds_section2_ghs_toxicity_repeated_exposures: List[
            SdsSection2GhsToxicityRepeatedExposure
        ] = [],
        sds_section1_manufacturers: List[SdsSection1Manufacturer] = [],
        sds_section1_importers: List[SdsSection1Importer] = [],
        sds_section3_list: List[SdsSection3] = [],
        sds_section8_jsoh_list: List[SdsSection8JSOH] = [],
        sds_section8_dnel_dmel_list: List[SdsSection8DNELDMEL] = [],
        sds_section8_acgih_list: List[SdsSection8ACGIH] = [],
        sds_section9_list: List[SdsSection9] = [],
        sds_section15_list: List[SdsSection15] = [],
    ):
        self.name = name
        self.sds_id = sds_id
        self.sds_section3_list = sds_section3_list
        self.sds_section1_manufacturers = sds_section1_manufacturers
        self.sds_section1_importers = sds_section1_importers
        self.sds_section2_label = sds_section2_label
        self.sds_section2_ghs = sds_section2_ghs
        self.sds_section2_ghs_reproductive_toxicities = (
            sds_section2_ghs_reproductive_toxicities
        )
        self.sds_section2_ghs_toxicity_single_exposures = (
            sds_section2_ghs_toxicity_single_exposures
        )
        self.sds_section2_ghs_toxicity_repeated_exposures = (
            sds_section2_ghs_toxicity_repeated_exposures
        )
        self.sds_section8_jsoh_list = sds_section8_jsoh_list
        self.sds_section8_dnel_dmel_list = sds_section8_dnel_dmel_list
        self.sds_section8_acgih_list = sds_section8_acgih_list
        self.sds_section9_list = sds_section9_list
        self.sds_section15_list = sds_section15_list
