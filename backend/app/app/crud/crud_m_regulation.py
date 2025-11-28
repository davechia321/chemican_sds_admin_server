from typing import List, Optional

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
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
        law_id_list: List[int] = [],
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

        if law_id_list:
            query = query.filter(MRegulation.law_id.in_(law_id_list))

        return query

    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100,
        search: Optional[str] = None,
        law_id_list: List[int] = [],
    ) -> List[MRegulation]:
        query = db.query(MRegulation)
        query = self._apply_filters(query, search, law_id_list)
        return query.order_by(MRegulation.id).offset(skip).limit(limit).all()

    def count(
        self,
        db: Session,
        *,
        search: Optional[str] = None,
        law_id_list: List[int] = [],
    ) -> int:
        query = db.query(MRegulation)
        query = self._apply_filters(query, search, law_id_list)
        return query.count()

    def remove(self, db: Session, *, id: int) -> Optional[MRegulation]:
        """Delete a regulation by ID."""
        obj = db.query(MRegulation).filter(MRegulation.id == id).first()
        if obj:
            db.delete(obj)
            db.flush()
        return obj

    def get_db_regulation_ids(self, db: Session, *, id: int) -> List[int]:
        """Get all db_regulation IDs linked to this m_regulation."""
        mappings = db.query(RegulationMapping).filter(
            RegulationMapping.m_regulation_id == id
        ).all()
        return [m.db_regulation_id for m in mappings]

    def get_db_regulation_ids_bulk(
        self, db: Session, *, ids: List[int]
    ) -> List[RegulationMapping]:
        """
        Get regulation mappings for multiple m_regulations in a single query.

        Returns:
            List of RegulationMapping objects.
        """
        if not ids:
            return []

        return db.query(RegulationMapping).filter(
            RegulationMapping.m_regulation_id.in_(ids)
        ).all()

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
    ) -> None:
        """
        Update the db_regulation mappings for an m_regulation.
        Caller is responsible for validating db_regulation_ids exist.
        """
        # Delete existing mappings
        db.query(RegulationMapping).filter(
            RegulationMapping.m_regulation_id == m_regulation_id
        ).delete()

        # Add new mappings using add_all
        mappings = [
            RegulationMapping(
                m_regulation_id=m_regulation_id,
                db_regulation_id=db_reg_id
            )
            for db_reg_id in db_regulation_ids
        ]
        db.add_all(mappings)
        db.flush()


m_regulation = CRUDMRegulation(MRegulation)
