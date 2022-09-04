from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.db.base_class import Base


class MPlan(Base):
    __tablename__ = "m_plan"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )
    name = Column(String, index=True)
    companies = relationship("Company")
