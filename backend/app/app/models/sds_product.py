from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Sequence,
)
from sqlalchemy.sql.functions import current_timestamp
from sqlalchemy.orm import relationship

from app.db.base_class import Base


class SdsProduct(Base):
    __tablename__ = "sds_product"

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

    sds = relationship("Sds", back_populates="sds_products")

    def __init__(
        self,
        name: str,
        sds_id: str,
    ):
        self.name = name
        self.sds_id = sds_id
