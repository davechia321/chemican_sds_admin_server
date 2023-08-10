from datetime import datetime
from typing import Optional

from app.crud.base import CRUDBase
from app.models.dynamic_list import DynamicList
from app.schemas.dynamic_list import DynamicListCreate, DynamicListUpdate
from sqlalchemy.orm import Session


class CRUDDynamicList(CRUDBase[DynamicList, DynamicListCreate, DynamicListUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[DynamicList]:
        data = (
            db.query(DynamicList)
            .filter(DynamicList.id == id)
            .filter(DynamicList.deleted_at.is_(None))  # noqa
            .first()
        )
        return data


    def get_multi(
        self, db: Session, *, limit: int, skip: int
    ) -> list[DynamicList]:
        data = (
            db.query(DynamicList)
            .filter(DynamicList.deleted_at.is_(None))  # noqa
            .offset(skip)
            .limit(limit)
            .all()
        )
        return data

    def get_multi_by_company_id(
        self, db: Session, *, company_id: str, limit: int, skip: int
    ) -> list[DynamicList]:
        data = (
            db.query(DynamicList)
            .filter(DynamicList.company_id == company_id)
            .filter(DynamicList.deleted_at.is_(None))  # noqa
            .offset(skip)
            .limit(limit)
            .all()
        )
        return data


    def delete(self, db: Session, *, id: int) -> Optional[DynamicList]:
        data = db.query(DynamicList).filter(DynamicList.id == id).first()
        data.deleted_at = datetime.now()

        return data

dynamic_list = CRUDDynamicList(DynamicList)
