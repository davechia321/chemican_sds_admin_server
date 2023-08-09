from typing import Dict, List, Optional

from app.crud.base import CRUDBase
from app.models.dynamic_list_result import DynamicListResult
from app.schemas.dynamic_list_result import (DynamicListResultCreate,
                                             DynamicListResultUpdate)
from sqlalchemy.orm import Session


class CRUDDynamicListResult(CRUDBase[DynamicListResult, DynamicListResultCreate, DynamicListResultUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[DynamicListResult]:
        data = (
            db.query(DynamicListResult)
            .filter(DynamicListResult.id == id)
            .filter(DynamicListResult.deleted_at.is_(None))  # noqa
            .first()
        )
        return data

    def upsert_dynamic_list_result(self, db: Session, obj_in: List[Dict]) -> List[DynamicListResult]:
        for obj in obj_in:
            db_obj = self.get_by_id(db=db, id=obj["id"])
            if db_obj:
                db_obj = self.update(db=db, obj_in=obj, db_obj=db_obj)
            else:
                db_obj = self.create(db=db, obj_in=obj)
            db.commit()
        return result_list_in_db


dynamic_list_result = CRUDDynamicListResult(DynamicListResult)
