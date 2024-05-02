from app.constant.enum import SourceTypeId
from app.models.base_model import BaseModel
from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship


class DynamicListResult(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "dynamic_list_result"

    deleted_at = Column(DateTime, default=None, nullable=True)
    id = Column(
        Integer,
        Sequence("dynamic_list_result_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    company_id = Column(
        String, ForeignKey("company.uuid", ondelete="CASCADE"), index=True, nullable=False
    )
    user_id = Column(
        String, ForeignKey("user.uuid", ondelete="CASCADE"), nullable=True
    )
    sds_id = Column(String, ForeignKey("sds.uuid", ondelete="CASCADE"), index=True, nullable=False)
    dynamic_list_id = Column(
        Integer, ForeignKey("dynamic_list.id", ondelete="CASCADE"), index=True, nullable=False
    )
    source = Column(Integer, index=True, nullable=False, server_default=str(SourceTypeId.BATCH.value))
    cause = Column(String, nullable=False, server_default="")
    note = Column(String, nullable=False, server_default="")

    sds = relationship("Sds", back_populates="dynamic_list_result")
