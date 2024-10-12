from sqlalchemy import Column, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class MCompanyFeature(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "m_company_feature"

    id = Column(String, primary_key=True, index=True, unique=True)
    name = Column(String, server_default="", nullable=False, comment="機能名")
    companies = relationship(
        "Company",
        secondary="company_active_feature",
        back_populates="company_active_features",
        lazy="noload"
    )

