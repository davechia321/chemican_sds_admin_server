from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel

from app.constant.enum import SignalWordId


class SdsSection2Label(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section2_label"

    id = Column(
        Integer,
        Sequence("sds_section2_label_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"))
    bomb = Column(Boolean, server_default="False", nullable=False)
    fire = Column(Boolean, server_default="False", nullable=False)
    fire_circle = Column(Boolean, server_default="False", nullable=False)
    gas = Column(Boolean, server_default="False", nullable=False)
    toxic = Column(Boolean, server_default="False", nullable=False)
    corrosion = Column(Boolean, server_default="False", nullable=False)
    exclamation = Column(Boolean, server_default="False", nullable=False)
    health = Column(Boolean, server_default="False", nullable=False)
    environment = Column(Boolean, server_default="False", nullable=False)
    signal_words = Column(String, server_default="", nullable=False)
    signal_word_id = Column(String, server_default=SignalWordId.NONE.value, nullable=False)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)
    sds_product = relationship(
        "SdsProduct", back_populates="sds_section2_label", uselist=False,
    )
