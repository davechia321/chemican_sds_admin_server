from typing import Optional

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.db.base_class import Base


class SdsType(Base):
    @declared_attr
    def __tablename__(cls):
        return "sds_type"

    id = Column(
        Integer,
        Sequence("sds_type_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    is_embedded = Column(Boolean, server_default="False", nullable=False)
    language_id = Column(Integer, ForeignKey("m_language.id"))
    fee = Column(Integer, server_default="0", nullable=False)

    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship("Sds", back_populates="sds_type", lazy="noload")

    def __init__(
        self,
        sds_id: str,
        is_embedded: bool = False,
        language_id: int = 44,
        fee: int = 0,
        deleted_at: Optional[str] = None,
    ):
        self.sds_id = sds_id
        self.is_embedded = is_embedded
        self.language_id = language_id
        self.fee = fee
        self.deleted_at = deleted_at
