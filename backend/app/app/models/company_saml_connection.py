from sqlalchemy import Column, ForeignKey, Integer, String, Boolean
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class CompanySamlConnection(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "company_saml_connection"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    company_id = Column(String, ForeignKey("company.uuid"), nullable=False)
    clerk_org_id = Column(String, nullable=False)
    domains = Column(ARRAY(String), nullable=False)
    saml_type = Column(String, nullable=False)
    auto_provisioning_enabled = Column(Boolean, nullable=False, default=False, server_default='false')
    company = relationship("Company", back_populates="saml_connections", uselist=False)
