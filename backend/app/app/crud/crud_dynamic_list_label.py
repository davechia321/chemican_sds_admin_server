from typing import Optional

from app.crud.base import CRUDBase
from app.models.dynamic_list_label import DynamicListLabel
from app.schemas.dynamic_list_label import (
    DynamicListLabelCreate,
    DynamicListLabelUpdate,
)
from sqlalchemy.orm import Session


class CRUDDynamicListLabel(
    CRUDBase[DynamicListLabel, DynamicListLabelCreate, DynamicListLabelUpdate]
):
    def get_by_id(self, db: Session, *, id: int) -> Optional[DynamicListLabel]:
        return db.query(DynamicListLabel).filter(DynamicListLabel.id == id).first()

    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100,
        type: Optional[str] = None,
        q: Optional[str] = None,
    ) -> list[DynamicListLabel]:
        query = db.query(DynamicListLabel)

        if type:
            query = query.filter(DynamicListLabel.type == type)

        if q:
            query = query.filter(
                (DynamicListLabel.name_ja.ilike(f"%{q}%")) |
                (DynamicListLabel.name_en.ilike(f"%{q}%"))
            )

        return query.order_by(DynamicListLabel.display_order).offset(skip).limit(limit).all()

    def count(self, db: Session, *, type: Optional[str] = None, q: Optional[str] = None) -> int:
        query = db.query(DynamicListLabel)

        if type:
            query = query.filter(DynamicListLabel.type == type)

        if q:
            query = query.filter(
                (DynamicListLabel.name_ja.ilike(f"%{q}%")) |
                (DynamicListLabel.name_en.ilike(f"%{q}%"))
            )

        return query.count()

    def remove(self, db: Session, *, id: int) -> DynamicListLabel:
        obj = db.query(DynamicListLabel).filter(DynamicListLabel.id == id).first()
        if obj:
            db.delete(obj)
            db.flush()
        return obj


dynamic_list_label = CRUDDynamicListLabel(DynamicListLabel)
