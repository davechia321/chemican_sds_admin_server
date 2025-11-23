from sqlalchemy import Column, Integer, ForeignKey, String, Boolean
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class CompanyFeatureEnforce2FA(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "company_feature_enforce_2fa"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    company_id = Column(String, ForeignKey("company.uuid"), nullable=False)
    enabled = Column(Boolean, nullable=False, default=False)
    company = relationship("Company", back_populates="company_feature_enforce_2fa", lazy="noload")