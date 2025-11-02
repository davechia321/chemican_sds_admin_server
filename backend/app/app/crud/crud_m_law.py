from typing import Optional
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.m_law import MLaw


class CRUDMLaw(CRUDBase[MLaw, MLaw, MLaw]):
    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100,
        search: Optional[str] = None,
    ) -> list[MLaw]:
        query = db.query(MLaw)

        if search:
            query = query.filter(MLaw.name.ilike(f"%{search}%"))

        return query.order_by(MLaw.id).offset(skip).limit(limit).all()

    def count(
        self,
        db: Session,
        *,
        search: Optional[str] = None,
    ) -> int:
        query = db.query(MLaw)

        if search:
            query = query.filter(MLaw.name.ilike(f"%{search}%"))

        return query.count()


m_law = CRUDMLaw(MLaw)
