from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp
from sqlalchemy.dialects.postgresql import ARRAY

from app.models.base_model import BaseModel


class SdsSection14(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section14"

    id = Column(
        Integer,
        Sequence("sds_section14_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    un_number = Column(String, server_default="", nullable=False)
    un_number_list = Column(ARRAY(String), nullable=False, server_default="{}")
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship("Sds", back_populates="sds_section14", lazy="noload")
