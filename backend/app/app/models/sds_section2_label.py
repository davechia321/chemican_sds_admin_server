from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Sequence,
)
from sqlalchemy.sql.functions import current_timestamp
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr

from app.db.base_class import Base


class SdsSection2Label(Base):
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
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds = relationship("Sds", back_populates="sds_section2_label", lazy="noload")

    def __init__(
        self,
        sds_id: str,
        bomb: bool = False,
        fire: bool = False,
        fire_circle: bool = False,
        gas: bool = False,
        toxic: bool = False,
        corrosion: bool = False,
        exclamation: bool = False,
        health: bool = False,
        environment: bool = False,
        signal_words: str = "",
    ):
        self.sds_id = sds_id
        self.bomb = bomb
        self.fire = fire
        self.fire_circle = fire_circle
        self.gas = gas
        self.toxic = toxic
        self.corrosion = corrosion
        self.exclamation = exclamation
        self.health = health
        self.environment = environment
        self.signal_words = signal_words
