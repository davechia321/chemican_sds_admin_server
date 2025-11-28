from typing import List, Optional

from sqlalchemy import cast, or_, String
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.db_regulation import DbRegulation
from app.models.regulation_mapping import RegulationMapping


class CRUDDbRegulation(CRUDBase[DbRegulation, DbRegulation, DbRegulation]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[DbRegulation]:
        """Get a db_regulation by ID."""
        return db.query(DbRegulation).filter(DbRegulation.id == id).first()

    def _apply_filters(
        self,
        query,
        search: Optional[str] = None,
        law_id_list: List[int] = [],
    ):
        """Apply search and filter conditions to query."""
        if search:
            query = query.filter(
                or_(
                    cast(DbRegulation.id, String).ilike(f"%{search}%"),
                    DbRegulation.name_ja.ilike(f"%{search}%"),
                    DbRegulation.name_en.ilike(f"%{search}%")
                )
            )

        if law_id_list:
            query = query.filter(DbRegulation.law_id.in_(law_id_list))

        return query

    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100,
        search: Optional[str] = None,
        law_id_list: List[int] = [],
    ) -> List[DbRegulation]:
        query = db.query(DbRegulation)
        query = self._apply_filters(query, search, law_id_list)
        return query.order_by(DbRegulation.id).offset(skip).limit(limit).all()

    def count(
        self,
        db: Session,
        *,
        search: Optional[str] = None,
        law_id_list: List[int] = [],
    ) -> int:
        query = db.query(DbRegulation)
        query = self._apply_filters(query, search, law_id_list)
        return query.count()

    def remove(self, db: Session, *, id: int) -> Optional[DbRegulation]:
        """
        Delete a db_regulation by ID.

        Note: Related regulation_mapping records are automatically deleted
        via ON DELETE CASCADE foreign key constraint.
        """
        obj = db.query(DbRegulation).filter(DbRegulation.id == id).first()
        if obj:
            db.delete(obj)
            db.flush()
        return obj

    def get_m_regulation_ids(self, db: Session, *, id: int) -> List[int]:
        """Get all m_regulation IDs linked to this db_regulation."""
        mappings = db.query(RegulationMapping).filter(
            RegulationMapping.db_regulation_id == id
        ).all()
        return [m.m_regulation_id for m in mappings]

    def get_m_regulation_ids_bulk(
        self, db: Session, *, ids: List[int]
    ) -> List[RegulationMapping]:
        """
        Get regulation mappings for multiple db_regulations in a single query.

        Returns:
            List of RegulationMapping objects.
        """
        if not ids:
            return []

        return db.query(RegulationMapping).filter(
            RegulationMapping.db_regulation_id.in_(ids)
        ).all()

    def update_m_regulation_mappings(
        self,
        db: Session,
        *,
        db_regulation_id: int,
        m_regulation_ids: List[int]
    ) -> None:
        """
        Update the m_regulation mappings for a db_regulation.
        Caller is responsible for validating m_regulation_ids exist.
        """
        # Delete existing mappings
        db.query(RegulationMapping).filter(
            RegulationMapping.db_regulation_id == db_regulation_id
        ).delete()

        # Add new mappings using add_all
        mappings = [
            RegulationMapping(
                m_regulation_id=m_reg_id,
                db_regulation_id=db_regulation_id
            )
            for m_reg_id in m_regulation_ids
        ]
        db.add_all(mappings)
        db.flush()


db_regulation = CRUDDbRegulation(DbRegulation)
