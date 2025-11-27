from typing import Any, Dict, List, Optional

from sqlalchemy import cast, or_, String
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.db_regulation import DbRegulation
from app.models.m_regulation import MRegulation
from app.models.regulation_mapping import RegulationMapping


class CRUDDbRegulation(CRUDBase[DbRegulation, DbRegulation, DbRegulation]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[DbRegulation]:
        """Get a db_regulation by ID."""
        return db.query(DbRegulation).filter(DbRegulation.id == id).first()

    def _apply_filters(
        self,
        query,
        search: Optional[str] = None,
        law_id: Optional[int] = None,
        law_ids: Optional[List[int]] = None,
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

        if law_ids is not None and len(law_ids) > 0:
            query = query.filter(DbRegulation.law_id.in_(law_ids))
        elif law_id is not None:
            query = query.filter(DbRegulation.law_id == law_id)

        return query

    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100,
        search: Optional[str] = None,
        law_id: Optional[int] = None,
        law_ids: Optional[List[int]] = None,
    ) -> List[DbRegulation]:
        query = db.query(DbRegulation)
        query = self._apply_filters(query, search, law_id, law_ids)
        return query.order_by(DbRegulation.id).offset(skip).limit(limit).all()

    def count(
        self,
        db: Session,
        *,
        search: Optional[str] = None,
        law_id: Optional[int] = None,
        law_ids: Optional[List[int]] = None,
    ) -> int:
        query = db.query(DbRegulation)
        query = self._apply_filters(query, search, law_id, law_ids)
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
            db.commit()
        return obj

    def get_m_regulation_ids(self, db: Session, *, id: int) -> List[int]:
        """Get all m_regulation IDs linked to this db_regulation."""
        mappings = db.query(RegulationMapping).filter(
            RegulationMapping.db_regulation_id == id
        ).all()
        return [m.m_regulation_id for m in mappings]

    def get_m_regulation_ids_bulk(
        self, db: Session, *, ids: List[int]
    ) -> Dict[int, List[int]]:
        """
        Get m_regulation IDs for multiple db_regulations in a single query.

        Returns:
            Dict mapping db_regulation_id to list of m_regulation_ids.
        """
        if not ids:
            return {}

        mappings = db.query(RegulationMapping).filter(
            RegulationMapping.db_regulation_id.in_(ids)
        ).all()

        result: Dict[int, List[int]] = {id_: [] for id_ in ids}
        for m in mappings:
            result[m.db_regulation_id].append(m.m_regulation_id)
        return result

    def get_with_m_regulation_ids(
        self, db: Session, *, regulation: DbRegulation
    ) -> Dict[str, Any]:
        """Get db_regulation with m_regulation_ids as a dict."""
        m_regulation_ids = self.get_m_regulation_ids(db, id=regulation.id)
        return {
            "id": regulation.id,
            "name_ja": regulation.name_ja,
            "name_en": regulation.name_en,
            "law_id": regulation.law_id,
            "created_at": regulation.created_at,
            "updated_at": regulation.updated_at,
            "m_regulation_ids": m_regulation_ids,
        }

    def get_multi_with_m_regulation_ids(
        self, db: Session, *, regulations: List[DbRegulation]
    ) -> List[Dict[str, Any]]:
        """
        Get multiple db_regulations with m_regulation_ids in optimized query.

        This avoids N+1 query problem by fetching all mappings in a single query.
        """
        if not regulations:
            return []

        ids = [r.id for r in regulations]
        id_to_m_reg_ids = self.get_m_regulation_ids_bulk(db, ids=ids)

        return [
            {
                "id": reg.id,
                "name_ja": reg.name_ja,
                "name_en": reg.name_en,
                "law_id": reg.law_id,
                "created_at": reg.created_at,
                "updated_at": reg.updated_at,
                "m_regulation_ids": id_to_m_reg_ids.get(reg.id, []),
            }
            for reg in regulations
        ]

    def update_m_regulation_mappings(
        self,
        db: Session,
        *,
        db_regulation_id: int,
        m_regulation_ids: List[int]
    ) -> List[int]:
        """
        Update the m_regulation mappings for a db_regulation.

        Returns:
            List of m_regulation IDs that were not found (skipped).
        """
        # Delete existing mappings
        db.query(RegulationMapping).filter(
            RegulationMapping.db_regulation_id == db_regulation_id
        ).delete()

        # Add new mappings
        not_found_ids = []
        for m_reg_id in m_regulation_ids:
            # Verify m_regulation exists
            m_reg = db.query(MRegulation).filter(MRegulation.id == m_reg_id).first()
            if m_reg:
                mapping = RegulationMapping(
                    m_regulation_id=m_reg_id,
                    db_regulation_id=db_regulation_id
                )
                db.add(mapping)
            else:
                not_found_ids.append(m_reg_id)

        db.commit()
        return not_found_ids


db_regulation = CRUDDbRegulation(DbRegulation)
