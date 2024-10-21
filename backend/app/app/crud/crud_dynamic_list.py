from datetime import datetime
from typing import Optional

from app.crud.base import CRUDBase
from app.models.dynamic_list import DynamicList
from app.schemas.dynamic_list import DynamicListCreate, DynamicListUpdate
from sqlalchemy.orm import Session, joinedload


class CRUDDynamicList(CRUDBase[DynamicList, DynamicListCreate, DynamicListUpdate]):  # noqa E501
    def create(self, db: Session, *, obj_in: DynamicListCreate) -> DynamicList:
        db_obj = DynamicList(
            company_id=obj_in.company_id,
            name=obj_in.name,
            description=obj_in.description,
            query=obj_in.query,
            is_query_ready=obj_in.is_query_ready,
            highlight=obj_in.highlight,
            created_by=obj_in.created_by,
            last_count=obj_in.last_count,
        )
        db.add(db_obj)
        db.flush()

        return db_obj

    def get_by_id(self, db: Session, *, id: int) -> Optional[DynamicList]:
        data = (
            db.query(DynamicList)
            .filter(DynamicList.id == id)
            .filter(DynamicList.deleted_at.is_(None))  # noqa
            .first()
        )
        return data

    def get_multi(self, db: Session, *, limit: Optional[int] = None, skip: Optional[int] = None) -> list[DynamicList]:  # noqa E501
        query = db.query(DynamicList).filter(DynamicList.deleted_at.is_(None)).options(joinedload(DynamicList.company))  # noqa

        if skip is not None:
            query = query.offset(skip)
        if limit is not None:
            query = query.limit(limit)

        data = query.all()
        return data

    def get_multi_by_company_id(
        self, db: Session, *, company_id: str, limit: int, skip: int
    ) -> list[DynamicList]:
        data = (
            db.query(DynamicList)
            .filter(DynamicList.company_id == company_id)
            .filter(DynamicList.deleted_at.is_(None))  # noqa
            .options(joinedload(DynamicList.company))
            .offset(skip)
            .limit(limit)
            .all()
        )
        return data

    # 動的リスト（親）は物理削除した方がいいかも
    def delete(self, db: Session, *, id: int) -> Optional[DynamicList]:
        obj = db.query(DynamicList).get(id)
        db.delete(obj)
        db_obj = db.commit()
        return db_obj

    def count(self, db: Session, *, company_id: Optional[str] = None) -> int:
        if company_id is None:
            return db.query(DynamicList).filter(DynamicList.deleted_at.is_(None)).count()  # noqa E501
        else:
            return (
                db.query(DynamicList)
                .filter(DynamicList.company_id == company_id)
                .filter(DynamicList.deleted_at.is_(None))
                .count()
            )

    def suspend_owned_by_company_id(self, db: Session, *, company_id: str):
        (db.query(DynamicList)
         .filter(DynamicList.company_id == company_id)
         .filter(DynamicList.created_by != "ケミカン運営")
         .update({DynamicList.suspended_at: datetime.now()}, synchronize_session="fetch"))
        db.flush()


dynamic_list = CRUDDynamicList(DynamicList)
