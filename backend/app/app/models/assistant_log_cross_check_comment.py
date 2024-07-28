from sqlalchemy import Column, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class AssistantLogCrossCheckComment(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "assistant_log_cross_check_comment"

    id = Column(
        Integer,
        Sequence("assistant_log_cross_check_comment_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        index=True,
    )
    user_id = Column(String, ForeignKey("admin_user.uuid"))
    user = relationship("AdminUser", back_populates="assistant_log_cross_check_comment", uselist=False)
    sds_id = Column(String, ForeignKey("sds.uuid"))
    assistant_log_cross_check_id = Column(Integer, ForeignKey("assistant_log_cross_check.id"))
    assistant_log_cross_checks = relationship(
        "AssistantLogCrossCheck", back_populates="assistant_log_cross_check_comment", uselist=True
    )
    comment = Column(String, default="", nullable=False)
