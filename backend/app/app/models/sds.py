from app.constant.enum import StatusId
from app.models.base_model import BaseModel
from sqlalchemy import (Column, Date, DateTime, ForeignKey, Integer, Sequence,
                        String, Text, ARRAY)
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
    updated_by = Column(String, ForeignKey("user.uuid"), nullable=True)
    status_id = Column(
        "status_id", Integer, ForeignKey("m_status.id"), default=f"{StatusId.DEFAULT}"
    )
    note = Column(Text, nullable=False, default="")
    admin_note = Column(Text, nullable=False, default="")
    revision_group_uuid = Column(String, nullable=True, default=None)

    published_at = Column(Date, default=None, nullable=True)
    revised_at = Column(Date, default=None, nullable=True)
    supplier_confirmed_at = Column(Date, default=None, nullable=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
    assessed_at = Column(Date, default=None, nullable=True)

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
    product_code_list = Column(ARRAY(String), nullable=True, default=list)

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
    assistant_log_reconfirmation = relationship(
        "AssistantLogReconfirmation", back_populates="sds", uselist=True, lazy="noload",
    )
    assistant_log_reanalysis = relationship(
        "AssistantLogReanalysis", back_populates="sds", uselist=True, lazy="noload",
    )
    sds_products = relationship(
        "SdsProduct",
        back_populates="sds",
        uselist=True,
        lazy="noload",
        primaryjoin="and_(Sds.uuid==SdsProduct.sds_id, SdsProduct.deleted_at.is_(None))",
        order_by='SdsProduct.id.asc()'
    )
    sds_section8 = relationship(
        "SdsSection8",
        back_populates="sds",
        uselist=False,
        lazy="noload",
        primaryjoin="and_(Sds.uuid==SdsSection8.sds_id, SdsSection8.deleted_at.is_(None))",
    )
    sds_section14 = relationship(
        "SdsSection14", back_populates="sds", uselist=False, lazy="noload",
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
    tags = relationship(
        'Tag',
        secondary='sds_tag',
        secondaryjoin="and_(Tag.id == foreign(SdsTag.tag_id), Tag.deleted_at.is_(None))",
        back_populates='sds',
    )
    sds_assignees = relationship(
        "SdsAssignee",
        back_populates="sds",
        lazy="noload",
        primaryjoin="Sds.uuid==foreign(SdsAssignee.sds_id)"
    )
