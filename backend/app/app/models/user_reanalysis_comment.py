from datetime import datetime

from app.models.base_model import BaseModel
from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship


class UserReanalysisComment(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "user_reanalysis_comment"

    id = Column(
        Integer,
        Sequence("user_reanalysis_comment_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    user_id = Column(String, ForeignKey("user.uuid"))
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds = relationship("Sds", back_populates="user_reanalysis_comment", uselist=True, foreign_keys=sds_id)
    comment = Column(String, default="", nullable=False, server_default="")
    user = relationship(
        "User", back_populates="user_reanalysis_comment", uselist=False, lazy="noload"
    )
