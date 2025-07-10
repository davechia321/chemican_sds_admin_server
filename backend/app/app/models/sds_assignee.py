from sqlalchemy import Column, ForeignKey, String, Integer
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class SdsAssignee(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_assignee"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    sds_id = Column(String, ForeignKey("sds.uuid"), primary_key=True, nullable=False)
    user_id = Column(String, ForeignKey("user.uuid"), primary_key=True, nullable=False)
    sds = relationship("Sds", back_populates="sds_assignees")
    user = relationship("User", backref="sds_assignees")
