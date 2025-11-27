from typing import Any, Dict, List, Optional

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.db_regulation import DbRegulation
from app.models.m_regulation import MRegulation
from app.models.regulation_mapping import RegulationMapping


class CRUDMRegulation(CRUDBase[MRegulation, MRegulation, MRegulation]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[MRegulation]:
        """Get a regulation by ID."""
        return db.query(MRegulation).filter(MRegulation.id == id).first()

    def _apply_filters(
        self,
        query,
        search: Optional[str] = None,
        law_id: Optional[int] = None,
        law_ids: Optional[List[int]] = None,
    ):
        """Apply search and filter conditions to query."""
        if search:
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
    ) -> List[MRegulation]:
        query = db.query(MRegulation)
        query = self._apply_filters(query, search, law_id, law_ids)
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
        query = self._apply_filters(query, search, law_id, law_ids)
        return query.count()

    def remove(self, db: Session, *, id: int) -> Optional[MRegulation]:
        """Delete a regulation by ID."""
        obj = db.query(MRegulation).filter(MRegulation.id == id).first()
        if obj:
            db.delete(obj)
            db.commit()
        return obj

    def get_db_regulation_ids(self, db: Session, *, id: int) -> List[int]:
        """Get all db_regulation IDs linked to this m_regulation."""
        mappings = db.query(RegulationMapping).filter(
            RegulationMapping.m_regulation_id == id
        ).all()
        return [m.db_regulation_id for m in mappings]

    def get_db_regulation_ids_bulk(
        self, db: Session, *, ids: List[int]
    ) -> Dict[int, List[int]]:
        """
        Get db_regulation IDs for multiple m_regulations in a single query.

        Returns:
            Dict mapping m_regulation_id to list of db_regulation_ids.
        """
        if not ids:
            return {}

        mappings = db.query(RegulationMapping).filter(
            RegulationMapping.m_regulation_id.in_(ids)
        ).all()

        result: Dict[int, List[int]] = {id_: [] for id_ in ids}
        for m in mappings:
            result[m.m_regulation_id].append(m.db_regulation_id)
        return result

    def get_with_db_regulation_ids(
        self, db: Session, *, regulation: MRegulation
    ) -> Dict[str, Any]:
        """Get m_regulation with db_regulation_ids as a dict."""
        db_regulation_ids = self.get_db_regulation_ids(db, id=regulation.id)
        return {
            "id": regulation.id,
            "name": regulation.name,
            "name_ja": regulation.name_ja,
            "name_en": regulation.name_en,
            "law_id": regulation.law_id,
            "created_at": regulation.created_at,
            "updated_at": regulation.updated_at,
            "db_regulation_ids": db_regulation_ids,
        }

    def get_multi_with_db_regulation_ids(
        self, db: Session, *, regulations: List[MRegulation]
    ) -> List[Dict[str, Any]]:
        """
        Get multiple m_regulations with db_regulation_ids in optimized query.

        This avoids N+1 query problem by fetching all mappings in one query.
        """
        if not regulations:
            return []

        ids = [r.id for r in regulations]
        id_to_db_reg_ids = self.get_db_regulation_ids_bulk(db, ids=ids)

        return [
            {
                "id": reg.id,
                "name": reg.name,
                "name_ja": reg.name_ja,
                "name_en": reg.name_en,
                "law_id": reg.law_id,
                "created_at": reg.created_at,
                "updated_at": reg.updated_at,
                "db_regulation_ids": id_to_db_reg_ids.get(reg.id, []),
            }
            for reg in regulations
        ]

    def get_sds_reference_count(self, db: Session, *, id: int) -> int:
        """Get count of SDS records referencing this regulation."""
        from app.models.sds_section15 import SdsSection15
        return db.query(SdsSection15).filter(
            (SdsSection15.regulation1_id == id) |
            (SdsSection15.regulation2_id == id) |
            (SdsSection15.regulation3_id == id) |
            (SdsSection15.regulation4_id == id) |
            (SdsSection15.regulation5_id == id)
        ).count()

    def update_db_regulation_mappings(
        self,
        db: Session,
        *,
        m_regulation_id: int,
        db_regulation_ids: List[int]
    ) -> List[int]:
        """
        Update the db_regulation mappings for an m_regulation.

        Returns:
            List of db_regulation IDs that were not found (skipped).
        """
        # Delete existing mappings
        db.query(RegulationMapping).filter(
            RegulationMapping.m_regulation_id == m_regulation_id
        ).delete()

        # Add new mappings
        not_found_ids = []
        for db_reg_id in db_regulation_ids:
            # Verify db_regulation exists
            db_reg = db.query(DbRegulation).filter(
                DbRegulation.id == db_reg_id
            ).first()
            if db_reg:
                mapping = RegulationMapping(
                    m_regulation_id=m_regulation_id,
                    db_regulation_id=db_reg_id
                )
                db.add(mapping)
            else:
                not_found_ids.append(db_reg_id)

        db.commit()
        return not_found_ids


m_regulation = CRUDMRegulation(MRegulation)
