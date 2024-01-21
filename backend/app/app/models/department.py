from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel


class Department(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "department"

    uuid = Column(String, primary_key=True, index=True)
    company_id = Column(String, ForeignKey("company.uuid"), nullable=False)
    name = Column(String, index=True, unique=True, nullable=False)
