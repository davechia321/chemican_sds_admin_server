from sqlalchemy import Column, Integer, ForeignKey, String
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel


class CompanyActiveFeature(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "company_active_feature"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    company_id = Column(Integer, ForeignKey("company.uuid"), nullable=False)
    company_feature_id = Column(String, ForeignKey("m_company_feature.id"), nullable=False)
