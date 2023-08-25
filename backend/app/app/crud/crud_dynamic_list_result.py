from datetime import datetime
from typing import Dict, List, Optional

from app.crud.base import CRUDBase
from app.models.dynamic_list_result import DynamicListResult
from app.models.sds import Sds
from app.schemas.dynamic_list_result import (DynamicListResultCreate,
                                             DynamicListResultUpdate)
from sqlalchemy.orm import Session, joinedload


class CRUDDynamicListResult(CRUDBase[DynamicListResult, DynamicListResultCreate, DynamicListResultUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[DynamicListResult]:
        data = (
            db.query(DynamicListResult)
            .filter(DynamicListResult.id == id)
            .filter(DynamicListResult.deleted_at.is_(None))  # noqa
            .first()
        )
        return data


    def get_multi_by_dynamic_list_id_and_company_id(self, db: Session, dynamic_list_id: int, company_id: str) -> List[DynamicListResult]:
        return (
            db.query(DynamicListResult)
            .options(joinedload(DynamicListResult.sds).joinedload(Sds.sds_products))
            .filter(
                DynamicListResult.dynamic_list_id == dynamic_list_id,
                DynamicListResult.company_id == company_id,
                DynamicListResult.deleted_at.is_(None)
            )
            .all()
        )


    def get_dynamic_list_result_count_by_list_id(self, db: Session, dynamic_list_id: int, company_id:str) -> int:
        return db.query(DynamicListResult).filter(DynamicListResult.dynamic_list_id == dynamic_list_id, DynamicListResult.company_id==company_id,DynamicListResult.deleted_at.is_(None)).count()


    def get_latest_update_by_list_id(self, db: Session, dynamic_list_id: int, company_id: str) -> Optional[datetime]:
        result = db.query(DynamicListResult).filter(DynamicListResult.dynamic_list_id == dynamic_list_id, DynamicListResult.company_id==company_id).order_by(DynamicListResult.updated_at.desc()).first()
        if result:
            return result.updated_at
        return None


    def get_by_dynamic_list_id_and_sds_id(self, db: Session, dynamic_list_id: int, sds_id: str) -> Optional[DynamicListResult]:
        return db.query(DynamicListResult).filter(
            DynamicListResult.dynamic_list_id == dynamic_list_id,
            DynamicListResult.sds_id == sds_id,
            DynamicListResult.deleted_at.is_(None)
        ).first()


    def update(self, db: Session, *, id: int) -> DynamicListResult:
        obj = db.query(DynamicListResult).filter(DynamicListResult.id == id).first()
        obj.updated_at = datetime.now()

        if obj.deleted_at:
            obj.deleted_at = None

        db.flush()

        return obj


    def delete(self, db: Session, *, id: int) -> DynamicListResult:
        obj = db.query(DynamicListResult).filter(DynamicListResult.id == id).first()
        obj.deleted_at = datetime.now()
        db.flush()

        return obj


    def get_all_by_dynamic_list_id(self, db: Session, dynamic_list_id: int) -> List[DynamicListResult]:
        return db.query(DynamicListResult).filter(DynamicListResult.dynamic_list_id == dynamic_list_id).all()


    def count(self, db: Session, *, company_id: Optional[str] = None) -> int:
        if company_id is None:
            return db.query(DynamicListResult).filter(DynamicListResult.deleted_at.is_(None)).count()
        else:
            return (
                db.query(DynamicListResult)
                .filter(DynamicListResult.company_id == company_id)
                .filter(DynamicListResult.deleted_at.is_(None))
                .count()
            )

dynamic_list_result = CRUDDynamicListResult(DynamicListResult)
