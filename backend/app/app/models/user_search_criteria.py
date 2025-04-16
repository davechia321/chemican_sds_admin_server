from sqlalchemy import Column, String, ForeignKey, JSON, DateTime
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel

class UserSearchCriteria(BaseModel):
    __tablename__ = "user_search_criteria"

    uuid = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("user.uuid"))
    company_id = Column(String, ForeignKey("company.uuid"))
    name = Column(String, nullable=False)
    criteria = Column(JSON, nullable=False, default={})
    deleted_at = Column(DateTime, default=None, nullable=True)

    user = relationship("User", back_populates="search_criteria", lazy="noload")
