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
            # Search in id, name, name_ja, and name_en
            # Try to parse as integer for ID search
            try:
                search_id = int(search)
                query = query.filter(
                    or_(
                        MLaw.id == search_id,
                        MLaw.name.ilike(f"%{search}%"),
                        MLaw.name_ja.ilike(f"%{search}%"),
                        MLaw.name_en.ilike(f"%{search}%")
                    )
                )
            except ValueError:
                # If not a valid integer, just search in text fields
                query = query.filter(
                    or_(
                        MLaw.name.ilike(f"%{search}%"),
                        MLaw.name_ja.ilike(f"%{search}%"),
                        MLaw.name_en.ilike(f"%{search}%")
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
            # Search in id, name, name_ja, and name_en
            # Try to parse as integer for ID search
            try:
                search_id = int(search)
                query = query.filter(
                    or_(
                        MLaw.id == search_id,
                        MLaw.name.ilike(f"%{search}%"),
                        MLaw.name_ja.ilike(f"%{search}%"),
                        MLaw.name_en.ilike(f"%{search}%")
                    )
                )
            except ValueError:
                # If not a valid integer, just search in text fields
                query = query.filter(
                    or_(
                        MLaw.name.ilike(f"%{search}%"),
                        MLaw.name_ja.ilike(f"%{search}%"),
                        MLaw.name_en.ilike(f"%{search}%")
                    )
                )

        return query.count()

    def remove(self, db: Session, *, id: int) -> Optional[MLaw]:
        """Delete a law by ID."""
        obj = db.query(MLaw).filter(MLaw.id == id).first()
        if obj:
            db.delete(obj)
            db.commit()
        return obj


m_law = CRUDMLaw(MLaw)
