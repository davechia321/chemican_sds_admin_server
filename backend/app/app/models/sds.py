from app.constant.enum import StatusId
from app.models.base_model import BaseModel
from sqlalchemy import (Column, Date, DateTime, ForeignKey, Integer, Sequence,
                        String, Text)
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship


class Sds(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds"
    id = Column(Integer, Sequence("sds_id_seq", start=1), autoincrement=True)
    uuid = Column(String(), primary_key=True, index=True, nullable=False)
    company_id = Column(String, ForeignKey("company.uuid"))
    name = Column(String, index=True)
    replaced_name = Column(String, index=True)
    timestamp = Column(Integer, nullable=False)
    created_by = Column(String, ForeignKey("user.uuid"), nullable=True)
    # TODO: 正規化完了後に削除
    created_department = Column(String, nullable=True)
    updated_by = Column(String, ForeignKey("user.uuid"))
    status_id = Column(
        "status_id", Integer, ForeignKey("m_status.id"), default=f"{StatusId.DEFAULT}"
    )
    note = Column(Text, nullable=False, default="")
    admin_note = Column(Text, nullable=False, default="")
    published_at = Column(Date, default=None, nullable=True)
    revised_at = Column(Date, default=None, nullable=True)
    deleted_at = Column(DateTime, default=None, nullable=True)

    company = relationship("Company", back_populates="sdses")
    user_reanalysis_comment = relationship(
        "UserReanalysisComment", back_populates="sds", uselist=True, lazy="noload",
        foreign_keys="[UserReanalysisComment.sds_id]",
        primaryjoin="and_(Sds.uuid==UserReanalysisComment.sds_id)",
    )
    created_user = relationship("User", back_populates="created_sdses",
                                uselist=False, foreign_keys=[created_by], lazy="noload")
    departments = relationship(
        "Department",
        secondary="sds_department",
        back_populates="sdses",
        uselist=True,
        order_by="Department.created_at.asc()",
        lazy="noload"
    )
    updated_user = relationship("User", back_populates="updated_sdses",
                                uselist=False, foreign_keys=[updated_by], lazy="noload",)
    assistant_logs = relationship(
        "AssistantLog",
        back_populates="sds",
        uselist=True,
        lazy="noload",
        primaryjoin="and_(Sds.uuid==AssistantLog.sds_id, AssistantLog.deleted_at.is_(None))",
    )
    assistant_log_cross_checks = relationship(
        "AssistantLogCrossCheck",
        back_populates="sds",
        uselist=True,
        lazy="noload",
        primaryjoin="and_(Sds.uuid==AssistantLogCrossCheck.sds_id, AssistantLogCrossCheck.deleted_at.is_(None))",
    )
    assistant_log_cannot_analysis = relationship(
        "AssistantLogCannotAnalysis", back_populates="sds", uselist=True, lazy="noload",
    )
    assistant_log_section8_list = relationship(
        "AssistantLogSection8", back_populates="sds", uselist=True, lazy="noload",
    )
    sds_products = relationship(
        "SdsProduct",
        back_populates="sds",
        uselist=True,
        lazy="noload",
        primaryjoin="and_(Sds.uuid==SdsProduct.sds_id, SdsProduct.deleted_at.is_(None))",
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
    sds_section8_list = relationship(
        "SdsSection8",
        back_populates="sds",
        uselist=True,
        lazy="noload",
        primaryjoin="and_(Sds.uuid==SdsSection8.sds_id, SdsSection8.deleted_at.is_(None))",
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
        "SdsSection14", back_populates="sds", uselist=False, lazy="noload",
    )
    sds_section15_list = relationship(
        "SdsSection15", back_populates="sds", uselist=True, lazy="noload",
    )
    sds_type = relationship(
        "SdsType", back_populates="sds", uselist=False, lazy="noload",
    )
    sds_section_updated_by_ai = relationship(
        "SdsSectionUpdatedByAi", back_populates="sds", uselist=False, lazy="noload",
    )
    dynamic_list_result = relationship(
        "DynamicListResult", back_populates="sds", uselist=True, lazy="noload", primaryjoin="and_(Sds.uuid==DynamicListResult.sds_id, DynamicListResult.deleted_at.is_(None))",
    )
    tags = relationship('Tag', secondary='sds_tag', back_populates='sds')

