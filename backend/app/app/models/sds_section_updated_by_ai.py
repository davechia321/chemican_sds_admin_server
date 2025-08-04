from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    Sequence,
    String,
)
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel


class SdsSectionUpdatedByAi(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section_updated_by_ai"

    id = Column(
        Integer,
        Sequence("sds_section_updated_by_ai_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    is_updated_product = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    is_updated_section0 = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    is_updated_section1 = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    is_updated_section2_ghs = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    is_updated_section2_label = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    is_updated_section3 = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    is_updated_section8 = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    is_updated_section8_acgih = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    is_updated_section8_jsoh = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    is_updated_section8_dnel_dmel = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    is_updated_section9 = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    is_updated_section14 = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    is_updated_section15 = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    is_data_copied_via_sds_hash = Column(Boolean, server_default="False", nullable=False)  # noqa: E501
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)  # noqa: E501
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship(
        "Sds",
        back_populates="sds_section_updated_by_ai",
        lazy="noload",
    )

