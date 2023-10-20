from sqlalchemy import Column
from sqlalchemy.dialects.postgresql import TIMESTAMP
from sqlalchemy.sql.functions import current_timestamp
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class BaseModel(Base):
    __abstract__ = True

    created_at = Column(
        "created_at",
        TIMESTAMP(timezone=False),
        server_default=current_timestamp(),
        nullable=False,
        comment="登録日時"
    )
    updated_at = Column(
        "updated_at",
        TIMESTAMP(timezone=False),
        server_default=current_timestamp(),
        nullable=False,
        onupdate=current_timestamp(),
        comment="最終更新日時"
    )
