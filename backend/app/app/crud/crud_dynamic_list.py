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


    def delete(self, db: Session, *, id: int) -> Optional[DynamicList]:
        data = db.query(DynamicList).filter(DynamicList.id == id).first()
        data.deleted_at = datetime.now()

        return data

dynamic_list = CRUDDynamicList(DynamicList)
