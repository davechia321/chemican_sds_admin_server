from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.crud.base import CRUDBase
from app.models.m_law import MLaw


class CRUDMLaw(CRUDBase[MLaw, MLaw, MLaw]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[MLaw]:
        """Get a law by ID."""
        return db.query(MLaw).filter(MLaw.id == id).first()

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
            # Search in name, name_ja, name_en, and name_searchable
            search_term = search.lower()
            query = query.filter(
                or_(
                    MLaw.name.ilike(f"%{search}%"),
                    MLaw.name_ja.ilike(f"%{search}%"),
                    MLaw.name_en.ilike(f"%{search}%"),
                    MLaw.name_searchable.ilike(f"%{search_term}%")
                )
            )

        return query.order_by(MLaw.id).offset(skip).limit(limit).all()

    def count(
        self,
        db: Session,
        *,
        search: Optional[str] = None,
    ) -> int:
        query = db.query(MLaw)

        if search:
            # Search in name, name_ja, name_en, and name_searchable
            search_term = search.lower()
            query = query.filter(
                or_(
                    MLaw.name.ilike(f"%{search}%"),
                    MLaw.name_ja.ilike(f"%{search}%"),
                    MLaw.name_en.ilike(f"%{search}%"),
                    MLaw.name_searchable.ilike(f"%{search_term}%")
                )
            )

        return query.count()


m_law = CRUDMLaw(MLaw)
