from sqlalchemy import Column, BigInteger, ForeignKey
from sqlalchemy.dialects.postgresql import TIMESTAMP
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import Base


class RegulationMapping(Base):
    """Many-to-many mapping between m_regulation and db_regulation."""
    __tablename__ = "regulation_mapping"

    m_regulation_id = Column(
        BigInteger,
        ForeignKey("m_regulation.id", ondelete="CASCADE"),
        primary_key=True
    )
    db_regulation_id = Column(
        BigInteger,
        ForeignKey("db_regulation.id", ondelete="CASCADE"),
        primary_key=True
    )
    created_at = Column(
        TIMESTAMP(timezone=False),
        server_default=current_timestamp(),
        nullable=False
    )
