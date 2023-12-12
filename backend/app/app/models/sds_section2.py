from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel
from app.constant.enum import Section2GHSItemId, Section2GHSCategoryId, Section2GHSHazardId  # noqa E501


class SdsSection2Hazard(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section2_hazard"

    id = Column(
        Integer,
        Sequence("sds_section2_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_section2_id = Column(Integer, ForeignKey("sds_section2.id"))
    hazard_id = Column(Integer, ForeignKey("m_sds_section2_ghs_hazard.id"))

    created_at = Column(
        DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_section2 = relationship(
        "SdsSection2",
        back_populates="sds_section2_hazard_list",
        uselist=False,
    )

    def to_text_hazard(self, lang: str = "jp") -> str:
        hazard = Section2GHSHazardId(self.hazard_id)
        if lang == "jp":
            return hazard.to_text_jp()
        if lang == "en":
            return hazard.to_text_en()
        return ""


class SdsSection2(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section2"

    id = Column(
        Integer,
        Sequence("sds_section2_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"))
    item_id = Column(Integer, ForeignKey("m_sds_section2_ghs_item.id"))
    category_id = Column(Integer, ForeignKey("m_sds_section2_ghs_category.id"))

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
        "SdsProduct", back_populates="sds_section2_list", uselist=False,
    )

    sds_section2_hazard_list = relationship(
        "SdsSection2Hazard",
        back_populates="sds_section2",
        uselist=True,
        primaryjoin="and_(SdsSection2.id==SdsSection2Hazard.sds_section2_id, SdsSection2Hazard.deleted_at.is_(None))",  # noqa E501
    )

    def to_text_item(self, lang: str = "jp") -> str:
        item = Section2GHSItemId(self.item_id)
        if lang == "jp":
            return item.to_text_jp()
        if lang == "en":
            return item.to_text_en()
        return ""

    def to_text_category(self, lang: str = "jp") -> str:
        item = Section2GHSCategoryId(self.category_id)
        if lang == "jp":
            return item.to_text_jp()
        if lang == "en":
            return item.to_text_en()
        return ""
