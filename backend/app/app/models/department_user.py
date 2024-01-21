from sqlalchemy import Column, ForeignKey, String
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel


class DepartmentUser(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "department_user"

    uuid = Column(String, primary_key=True, index=True, server_default="gen_random_uuid()")
    department_id = Column(String, ForeignKey("department.uuid"), nullable=False)
    user_id = Column(String, ForeignKey("user.uuid"), nullable=False)
