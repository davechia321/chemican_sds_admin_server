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

    def get_db_regulation_ids(self, db: Session, *, id: int) -> List[int]:
        """Get all db_regulation IDs linked to this m_regulation."""
        mappings = db.query(RegulationMapping).filter(
            RegulationMapping.m_regulation_id == id
        ).all()
        return [m.db_regulation_id for m in mappings]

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
        """Update the db_regulation mappings for an m_regulation."""
        # Delete existing mappings
        db.query(RegulationMapping).filter(
            RegulationMapping.m_regulation_id == m_regulation_id
        ).delete()

        # Add new mappings
        for db_reg_id in db_regulation_ids:
            # Verify db_regulation exists
            db_reg = db.query(DbRegulation).filter(DbRegulation.id == db_reg_id).first()
            if db_reg:
                mapping = RegulationMapping(
                    m_regulation_id=m_regulation_id,
                    db_regulation_id=db_reg_id
                )
                db.add(mapping)

        db.commit()


m_regulation = CRUDMRegulation(MRegulation)
