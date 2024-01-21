from sqlalchemy import Column, ForeignKey, String
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel


class SdsDepartment(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_department"

    uuid = Column(String, primary_key=True, index=True)
    department_id = Column(String, ForeignKey("department.uuid"), nullable=False)
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
