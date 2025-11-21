from typing import Optional

from app.crud.base import CRUDBase
from app.models.dynamic_list_template_category import DynamicListCategory
from app.schemas.dynamic_list_template_category import (
    DynamicListCategoryCreate,
    DynamicListCategoryUpdate,
)
from sqlalchemy.orm import Session


class CRUDDynamicListCategory(
    CRUDBase[
        DynamicListCategory,
        DynamicListCategoryCreate,
        DynamicListCategoryUpdate,
    ]
):
    def get_by_id(
        self, db: Session, *, id: int
    ) -> Optional[DynamicListCategory]:
        return (
            db.query(DynamicListCategory)
            .filter(DynamicListCategory.id == id)
            .first()
        )

    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100,
        q: Optional[str] = None,
    ) -> list[DynamicListCategory]:
        query = db.query(DynamicListCategory)
        if q:
            query = query.filter(
                (DynamicListCategory.name_ja.ilike(f"%{q}%")) |
                (DynamicListCategory.name_en.ilike(f"%{q}%"))
            )
        return query.order_by(DynamicListCategory.display_order).offset(skip).limit(limit).all()

    def count(self, db: Session, q: Optional[str] = None) -> int:
        query = db.query(DynamicListCategory)
        if q:
            query = query.filter(
                (DynamicListCategory.name_ja.ilike(f"%{q}%")) |
                (DynamicListCategory.name_en.ilike(f"%{q}%"))
            )
        return query.count()

    def remove(self, db: Session, *, id: int) -> DynamicListCategory:
        obj = db.query(DynamicListCategory).filter(DynamicListCategory.id == id).first()
        if obj:
            db.delete(obj)
            db.flush()
        return obj


dynamic_list_category = CRUDDynamicListCategory(
    DynamicListCategory
)
