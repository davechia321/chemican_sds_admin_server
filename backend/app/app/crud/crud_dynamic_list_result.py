from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

from app.constant.enum import SourceTypeId
from app.crud.base import CRUDBase
from app.models.dynamic_list_result import DynamicListResult
from app.models.sds import Sds
from app.schemas.dynamic_list_result import (DynamicListResultCreate,
                                             DynamicListResultUpdate)
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session, joinedload, subqueryload


class CRUDDynamicListResult(
    CRUDBase[DynamicListResult, DynamicListResultCreate, DynamicListResultUpdate]
):
    def get_by_id(self, db: Session, *, id: int) -> Optional[DynamicListResult]:
        data = (
            db.query(DynamicListResult)
            .filter(DynamicListResult.id == id)
            .filter(DynamicListResult.deleted_at.is_(None))  # noqa
            .first()
        )
        return data

    def get_multi_by_dynamic_list_id_and_company_id(
        self,
        db: Session,
        dynamic_list_id: int,
        company_id: str,
    ) -> List[DynamicListResult]:
        return (
            db.query(DynamicListResult)
            .options(
                joinedload(DynamicListResult.sds).joinedload(Sds.dynamic_list_result),
                joinedload(DynamicListResult.sds).subqueryload(Sds.created_user),
                joinedload(DynamicListResult.sds).joinedload(Sds.sds_products),
                joinedload(DynamicListResult.sds).subqueryload(Sds.departments),
            )
            .filter(
                DynamicListResult.dynamic_list_id == dynamic_list_id,
                DynamicListResult.company_id == company_id,
                DynamicListResult.deleted_at.is_(None)
                
            )
            .order_by(DynamicListResult.created_at.desc())
            .all()
        )

    def get_dynamic_list_result_count_by_list_id(self, db: Session, dynamic_list_id: int, company_id: str) -> int:
        return db.query(DynamicListResult).filter(DynamicListResult.dynamic_list_id == dynamic_list_id, DynamicListResult.company_id == company_id, DynamicListResult.deleted_at.is_(None)).count()

    def get_latest_update_by_list_id(self, db: Session, dynamic_list_id: int, company_id: str) -> Optional[datetime]:
        result = db.query(DynamicListResult).filter(DynamicListResult.dynamic_list_id == dynamic_list_id,
                                                    DynamicListResult.company_id == company_id).order_by(DynamicListResult.created_at.desc()).first()
        if result:
            return result.created_at
        return None

    def get_by_dynamic_list_id_and_sds_id(self, db: Session, dynamic_list_id: int, sds_id: str, show_deleted_at: bool = False) -> Optional[DynamicListResult]:
        query = db.query(DynamicListResult).filter(
            DynamicListResult.dynamic_list_id == dynamic_list_id, DynamicListResult.sds_id == sds_id)
        if show_deleted_at is False:
            query = query.filter(DynamicListResult.deleted_at.is_(None))
        return query.first()

    def update(
        self,
        db: Session,
        *,
        db_obj: DynamicListResult,
        obj_in: Dict[str, Any]
    ) -> DynamicListResult:
        obj_data = jsonable_encoder(db_obj)
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.dict(exclude_unset=True)
        for field in obj_data:
            if field in update_data:
                setattr(db_obj, field, update_data[field])
        db.add(db_obj)
        db.flush()

        return db_obj

    def delete(self, db: Session, *, id: int) -> DynamicListResult:
        obj = db.query(DynamicListResult).filter(
            DynamicListResult.id == id).first()
        obj.deleted_at = datetime.now()
        db.flush()

        return obj

    def get_all_by_dynamic_list_id(self, db: Session, dynamic_list_id: int) -> List[DynamicListResult]:
        return db.query(DynamicListResult).filter(DynamicListResult.dynamic_list_id == dynamic_list_id).all()

    def get_all_ids_by_dynamic_list_id(self, db: Session, dynamic_list_id: int) -> List[Tuple[int, str]]:
        return db.query(DynamicListResult.id, DynamicListResult.sds_id).filter(
            DynamicListResult.dynamic_list_id == dynamic_list_id
        ).all()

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


    def batch_delete_unneeded_results(self, db: Session, dynamic_list_id: int, current_sds_ids: List[str]) -> None:
        db.query(DynamicListResult).filter(
            DynamicListResult.dynamic_list_id == dynamic_list_id,
            DynamicListResult.sds_id.notin_(current_sds_ids),
            DynamicListResult.source == SourceTypeId.BATCH.value,
            DynamicListResult.deleted_at.is_(None)
        ).update(
            {DynamicListResult.deleted_at: datetime.now()},
            synchronize_session=False
        )
        db.commit()

dynamic_list_result = CRUDDynamicListResult(DynamicListResult)
