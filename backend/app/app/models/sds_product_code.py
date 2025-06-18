from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declared_attr

from app.models.base_model import BaseModel


class SdsProductCode(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_product_code"

    uuid = Column(String, primary_key=True, index=True)
    product_code = Column(String, nullable=False)
    sds_id = Column(String, ForeignKey('sds.uuid'))

    sds = relationship("Sds", back_populates="product_codes")
