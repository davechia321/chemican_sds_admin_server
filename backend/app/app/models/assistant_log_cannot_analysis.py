from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel

# from .user import User  # noqa: F401
# from .sds import Sds  # noqa: F401


class AssistantLogCannotAnalysis(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "assistant_log_cannot_analysis"

    id = Column(
        Integer,
        Sequence("assistant_log_cannot_analysis_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    user_id = Column(String, ForeignKey("user.uuid"))
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds = relationship("Sds", back_populates="assistant_log_cannot_analysis", uselist=True)
    comment = Column(String, default="", nullable=False)
