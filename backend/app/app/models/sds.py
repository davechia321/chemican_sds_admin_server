from datetime import date, datetime
from typing import List, Optional

from app.constant.enum import StatusId
from app.db.base_class import Base
from app.models.assistant_log_section8 import AssistantLogSection8
from app.models.sds_product import SdsProduct
from app.models.sds_section8 import (
    SdsSection8,
    SdsSection8JSOH,
    SdsSection8DNELDMEL,
    SdsSection8ACGIH,
)
from app.models.sds_section9 import SdsSection9
from app.models.sds_section14 import SdsSection14
from app.models.sds_section1 import SdsSection1Importer, SdsSection1Manufacturer
from app.models.sds_section2_ghs import (
    SdsSection2Ghs,
    SdsSection2GhsReproductiveToxicity,
    SdsSection2GhsToxicityRepeatedExposure,
    SdsSection2GhsToxicitySingleExposure,
)
from app.models.sds_section3 import SdsSection3
from app.models.sds_section2_label import SdsSection2Label
from app.models.sds_type import SdsType
from sqlalchemy import (
    Column,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    Sequence,
    String,
    Text,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp


class Sds(Base):
    id = Column(Integer, Sequence("sds_id_seq", start=1), autoincrement=True)
    uuid = Column(String, primary_key=True, index=True, nullable=False)
    company_id = Column(String, ForeignKey("company.uuid"))
    name = Column(String, index=True)
    timestamp = Column(Integer, nullable=False)
    updated_by = Column(String, ForeignKey("user.uuid"))
    company_name = Column(String, nullable=False, default="")
    status_id = Column(
        "status_id", Integer, ForeignKey("m_status.id"), default=f"{StatusId.DEFAULT}"
    )
    note = Column(Text, nullable=False, default="")
    published_at = Column(Date, default=None, nullable=True)
    revised_at = Column(Date, default=None, nullable=True)
    created_at = Column(DateTime, default=datetime.now(), nullable=False)
    updated_at = Column(
        DateTime, default=datetime.now(), onupdate=current_timestamp(), nullable=False,
    )
    deleted_at = Column(DateTime, default=None, nullable=True)

    company = relationship("Company", back_populates="sdses")
    user = relationship("User", back_populates="sdses", uselist=False)
    assistant_logs = relationship("AssistantLog", back_populates="sds", uselist=True)
    assistant_log_cross_checks = relationship(
        "AssistantLogCrossCheck", back_populates="sds", uselist=True
    )
    assistant_log_cannot_analysis = relationship(
        "AssistantLogCannotAnalysis", back_populates="sds", uselist=True
    )
    assistant_log_section8_list = relationship(
        "AssistantLogSection8", back_populates="sds", uselist=True
    )
    sds_products = relationship(
        "SdsProduct", back_populates="sds", uselist=True, lazy="joined"
    )
    sds_section1_manufacturers = relationship(
        "SdsSection1Manufacturer",
        back_populates="sds",
        uselist=True,
        cascade="all, delete-orphan",
        lazy="noload",
    )
    sds_section1_importers = relationship(
        "SdsSection1Importer",
        back_populates="sds",
        uselist=True,
        cascade="all, delete-orphan",
        lazy="noload",
    )
    sds_section2_label = relationship(
        "SdsSection2Label", back_populates="sds", uselist=False, lazy="joined"
    )
    sds_section2_ghs = relationship(
        "SdsSection2Ghs", back_populates="sds", uselist=False, lazy="joined"
    )
    sds_section2_ghs_reproductive_toxicities = relationship(
        "SdsSection2GhsReproductiveToxicity",
        back_populates="sds",
        uselist=True,
        lazy="joined",
    )
    sds_section2_ghs_toxicity_single_exposures = relationship(
        "SdsSection2GhsToxicitySingleExposure",
        back_populates="sds",
        uselist=True,
        lazy="joined",
    )
    sds_section2_ghs_toxicity_repeated_exposures = relationship(
        "SdsSection2GhsToxicityRepeatedExposure",
        back_populates="sds",
        uselist=True,
        lazy="joined",
    )
    sds_section3_list = relationship(
        "SdsSection3", back_populates="sds", uselist=True, lazy="noload",
    )
    sds_section8_list = relationship(
        "SdsSection8", back_populates="sds", uselist=True, lazy="noload",
    )
    sds_section8_jsoh_list = relationship(
        "SdsSection8JSOH", back_populates="sds", uselist=True, lazy="noload",
    )
    sds_section8_dnel_dmel_list = relationship(
        "SdsSection8DNELDMEL", back_populates="sds", uselist=True, lazy="noload",
    )
    sds_section8_acgih_list = relationship(
        "SdsSection8ACGIH", back_populates="sds", uselist=True, lazy="noload",
    )
    sds_section9_list = relationship(
        "SdsSection9", back_populates="sds", uselist=True, lazy="noload",
    )
    sds_section14 = relationship(
        "SdsSection14", back_populates="sds", uselist=False, lazy="joined",
    )
    sds_type = relationship(
        "SdsType", back_populates="sds", uselist=False, lazy="noload",
    )

    def __init__(
        self,
        sds_section2_ghs: SdsSection2Ghs,
        sds_section14: SdsSection14,
        uuid: Optional[str] = None,
        company_id: Optional[str] = None,
        name: Optional[str] = None,
        timestamp: Optional[int] = None,
        updated_by: Optional[str] = None,
        company_name: Optional[str] = None,
        status_id: Optional[int] = None,
        note: Optional[str] = None,
        published_at: Optional[date] = None,
        revised_at: Optional[date] = None,
        deleted_at: Optional[datetime] = None,
        sds_products: List[SdsProduct] = [],
        assistant_log_section8_list: List[AssistantLogSection8] = [],
        sds_section1_manufacturers: List[SdsSection1Manufacturer] = [],
        sds_section1_importers: List[SdsSection1Importer] = [],
        sds_section2_label: Optional[SdsSection2Label] = None,
        sds_section2_ghs_reproductive_toxicities: List[
            SdsSection2GhsReproductiveToxicity
        ] = [],
        sds_section2_ghs_toxicity_single_exposures: List[
            SdsSection2GhsToxicitySingleExposure
        ] = [],
        sds_section2_ghs_toxicity_repeated_exposures: List[
            SdsSection2GhsToxicityRepeatedExposure
        ] = [],
        sds_section3_list: List[SdsSection3] = [],
        sds_section8_list: List[SdsSection8] = [],
        sds_section8_jsoh_list: List[SdsSection8JSOH] = [],
        sds_section8_dnel_dmel_list: List[SdsSection8DNELDMEL] = [],
        sds_section8_acgih_list: List[SdsSection8ACGIH] = [],
        sds_section9_list: List[SdsSection9] = [],
        sds_type: Optional[SdsType] = None,
    ):
        self.uuid = uuid
        self.company_id = company_id
        self.name = name
        self.timestamp = timestamp
        self.updated_by = updated_by
        self.company_name = company_name
        self.status_id = status_id
        self.note = note
        self.published_at = published_at
        self.revised_at = revised_at
        self.deleted_at = deleted_at
        self.assistant_log_section8_list = assistant_log_section8_list
        self.sds_products = sds_products
        self.sds_section1_manufacturers = sds_section1_manufacturers
        self.sds_section1_importers = sds_section1_importers
        self.sds_section2_label = sds_section2_label
        self.sds_section2_ghs = sds_section2_ghs
        self.sds_section2_ghs_toxicity_repeated_exposures = (
            sds_section2_ghs_toxicity_repeated_exposures
        )
        self.sds_section2_ghs_toxicity_single_exposures = (
            sds_section2_ghs_toxicity_single_exposures
        )
        self.sds_section2_ghs_reproductive_toxicities = (
            sds_section2_ghs_reproductive_toxicities
        )
        self.sds_section3_list = sds_section3_list
        self.sds_section8_list = sds_section8_list
        self.sds_section8_jsoh_list = sds_section8_jsoh_list
        self.sds_section8_dnel_dmel_list = sds_section8_dnel_dmel_list
        self.sds_section8_acgih_list = sds_section8_acgih_list
        self.sds_section9_list = sds_section9_list
        self.sds_section14 = sds_section14
        self.sds_type = sds_type
