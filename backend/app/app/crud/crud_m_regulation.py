from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.crud.base import CRUDBase
from app.models.m_regulation import MRegulation


class CRUDMRegulation(CRUDBase[MRegulation, MRegulation, MRegulation]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[MRegulation]:
        """Get a regulation by ID."""
        return db.query(MRegulation).filter(MRegulation.id == id).first()

    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100,
        search: Optional[str] = None,
        law_id: Optional[int] = None,
        law_ids: Optional[List[int]] = None,
    ) -> list[MRegulation]:
        query = db.query(MRegulation)

        if search:
            # Search in id, name, name_ja, and name_en
            # Try to parse as integer for ID search
            try:
                search_id = int(search)
                query = query.filter(
                    or_(
                        MRegulation.id == search_id,
                        MRegulation.name.ilike(f"%{search}%"),
                        MRegulation.name_ja.ilike(f"%{search}%"),
                        MRegulation.name_en.ilike(f"%{search}%")
                    )
                )
            except ValueError:
                # If not a valid integer, just search in text fields
                query = query.filter(
                    or_(
                        MRegulation.name.ilike(f"%{search}%"),
                        MRegulation.name_ja.ilike(f"%{search}%"),
                        MRegulation.name_en.ilike(f"%{search}%")
                    )
                )

        if law_ids is not None and len(law_ids) > 0:
            query = query.filter(MRegulation.law_id.in_(law_ids))
        elif law_id is not None:
            query = query.filter(MRegulation.law_id == law_id)

        return query.order_by(MRegulation.id).offset(skip).limit(limit).all()

    def count(
        self,
        db: Session,
        *,
        search: Optional[str] = None,
        law_id: Optional[int] = None,
        law_ids: Optional[List[int]] = None,
    ) -> int:
        query = db.query(MRegulation)

        if search:
            # Search in id, name, name_ja, and name_en
            # Try to parse as integer for ID search
            try:
                search_id = int(search)
                query = query.filter(
                    or_(
                        MRegulation.id == search_id,
                        MRegulation.name.ilike(f"%{search}%"),
                        MRegulation.name_ja.ilike(f"%{search}%"),
                        MRegulation.name_en.ilike(f"%{search}%")
                    )
                )
            except ValueError:
                # If not a valid integer, just search in text fields
                query = query.filter(
                    or_(
                        MRegulation.name.ilike(f"%{search}%"),
                        MRegulation.name_ja.ilike(f"%{search}%"),
                        MRegulation.name_en.ilike(f"%{search}%")
                    )
                )

        if law_ids is not None and len(law_ids) > 0:
            query = query.filter(MRegulation.law_id.in_(law_ids))
        elif law_id is not None:
            query = query.filter(MRegulation.law_id == law_id)

        return query.count()

    def remove(self, db: Session, *, id: int) -> Optional[MRegulation]:
        """Delete a regulation by ID."""
        obj = db.query(MRegulation).filter(MRegulation.id == id).first()
        if obj:
            db.delete(obj)
            db.commit()
        return obj


m_regulation = CRUDMRegulation(MRegulation)
