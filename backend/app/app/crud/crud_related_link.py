from typing import Optional

from app.crud.base import CRUDBase
from app.models.related_link import RelatedLink
from app.schemas.related_link import RelatedLinkCreate, RelatedLinkUpdate
from app.constant.enum import RelatedLinkType
from sqlalchemy.orm import Session


class CRUDRelatedLink(CRUDBase[RelatedLink, RelatedLinkCreate, RelatedLinkUpdate]):
    def create(self, db: Session, *, obj_in: RelatedLinkCreate) -> RelatedLink:
        obj_in_data = obj_in.model_dump()
        db_obj = RelatedLink(**obj_in_data)
        db.add(db_obj)
        db.flush()
        return db_obj

    def get_by_id(self, db: Session, *, id: int) -> Optional[RelatedLink]:
        return db.query(RelatedLink).filter(RelatedLink.id == id).first()

    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100,
        type: Optional[RelatedLinkType] = None,
        q: Optional[str] = None,
    ) -> list[RelatedLink]:
        query = db.query(RelatedLink)

        if type:
            query = query.filter(RelatedLink.type == type)

        if q:
            query = query.filter(
                (RelatedLink.name_ja.ilike(f"%{q}%")) |
                (RelatedLink.name_en.ilike(f"%{q}%")) |
                (RelatedLink.url.ilike(f"%{q}%"))
            )

        return query.order_by(RelatedLink.created_at.desc()).offset(skip).limit(limit).all()

    def count(
        self, db: Session, *, type: Optional[RelatedLinkType] = None, q: Optional[str] = None
    ) -> int:
        query = db.query(RelatedLink)

        if type:
            query = query.filter(RelatedLink.type == type)

        if q:
            query = query.filter(
                (RelatedLink.name_ja.ilike(f"%{q}%")) |
                (RelatedLink.name_en.ilike(f"%{q}%")) |
                (RelatedLink.url.ilike(f"%{q}%"))
            )

        return query.count()

    def update(
        self,
        db: Session,
        *,
        db_obj: RelatedLink,
        obj_in: RelatedLinkUpdate
    ) -> RelatedLink:
        obj_in_data = obj_in.model_dump(exclude_unset=True)
        for field, value in obj_in_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        db.flush()
        return db_obj

    def remove(self, db: Session, *, id: int) -> RelatedLink:
        obj = db.query(RelatedLink).filter(RelatedLink.id == id).first()
        if obj:
            db.delete(obj)
            db.flush()
        return obj


related_link = CRUDRelatedLink(RelatedLink)
