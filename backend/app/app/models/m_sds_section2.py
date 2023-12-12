from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel


class MSdsSection2GHSItem(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "m_sds_section2_ghs_item"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
    name = Column(String, index=True)


class MSdsSection2GHSCategory(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "m_sds_section2_ghs_category"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
    name = Column(String, index=True)


class MSdsSection2GHSHazard(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "m_sds_section2_ghs_hazard"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    deleted_at = Column(DateTime, default=None, nullable=True)
    name = Column(String, index=True)
