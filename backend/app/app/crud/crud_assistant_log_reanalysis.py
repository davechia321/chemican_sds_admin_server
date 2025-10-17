from datetime import datetime
from typing import List, Optional

from sqlalchemy.orm import Session, joinedload

from app.crud.base import CRUDBase
from app.models.assistant_log_reanalysis import AssistantLogReanalysis
from app.schemas.assistant_log_reanalysis import (
    AssistantLogReanalysisBase,
    AssistantLogReanalysisCreate,
    AssistantLogReanalysisUpdate,
)


class CRUDAssistantLogReanalysis(
    CRUDBase[
        AssistantLogReanalysis,
        AssistantLogReanalysisBase,
        AssistantLogReanalysisCreate,
    ]
):
    def get_by_id(self, db: Session, *, id: int) -> Optional[AssistantLogReanalysis]:
        return (
            db.query(AssistantLogReanalysis)
            .filter(AssistantLogReanalysis.id == id)
            .filter(AssistantLogReanalysis.deleted_at.is_(None))
            .first()
        )

    def find_by_sds_id(
        self, db: Session, *, sds_id: str
    ) -> List[AssistantLogReanalysis]:
        return (
            db.query(AssistantLogReanalysis)
            .options(joinedload(AssistantLogReanalysis.user))
            .filter(AssistantLogReanalysis.sds_id == sds_id)
            .filter(AssistantLogReanalysis.deleted_at.is_(None))
            .order_by(AssistantLogReanalysis.created_at.asc())
            .all()
        )

    def create(
        self, db: Session, *, obj_in: AssistantLogReanalysisCreate
    ) -> AssistantLogReanalysis:
        db_obj = AssistantLogReanalysis(
            user_id=obj_in.user_id,
            sds_id=obj_in.sds_id,
            started_at=obj_in.started_at,
            ended_at=obj_in.ended_at,
            deleted_at=obj_in.deleted_at,
        )
        db.add(db_obj)
        db.flush()
        return db_obj

    def update(
        self, db: Session, *, id: int, obj_in: AssistantLogReanalysisUpdate
    ) -> AssistantLogReanalysis:
        assistant_log_reanalysis: Optional[AssistantLogReanalysis] = (
            db.query(AssistantLogReanalysis)
            .filter(AssistantLogReanalysis.id == id)
            .filter(AssistantLogReanalysis.deleted_at.is_(None))
            .first()
        )
        if assistant_log_reanalysis is None:
            raise Exception("Assistant log reanalysis not found")

        if obj_in.started_at is not None:
            assistant_log_reanalysis.started_at = obj_in.started_at
        if obj_in.ended_at is not None:
            assistant_log_reanalysis.ended_at = obj_in.ended_at
        if obj_in.deleted_at is not None:
            assistant_log_reanalysis.deleted_at = obj_in.deleted_at

        db.flush()
        return assistant_log_reanalysis

    def delete(self, db: Session, *, id: int) -> AssistantLogReanalysis:
        obj = (
            db.query(AssistantLogReanalysis)
            .filter(AssistantLogReanalysis.id == id)
            .first()
        )
        if obj is None:
            raise Exception("Assistant log reanalysis not found")
        obj.deleted_at = datetime.now()
        db.flush()
        return obj


assistant_log_reanalysis = CRUDAssistantLogReanalysis(AssistantLogReanalysis)

