from typing import Optional, List

from sqlalchemy.orm import Session, joinedload

from app.crud.base import CRUDBase
from app.models.assistant_log import AssistantLog
from app.schemas.assistant_log import (
    AssistantLogBase,
    AssistantLogCreate,
    AssistantLogUpdate,
)


class CRUDAssistantLog(CRUDBase[AssistantLog, AssistantLogBase, AssistantLogCreate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[AssistantLog]:
        data = (
            db.query(AssistantLog)
            .filter(AssistantLog.id == id)
            .filter(AssistantLog.deleted_at.is_(None))  # noqa
            .first()
        )
        return data

    def get_by_user_id(
        self,
        db: Session,
        *,
        user_id: str,
        offset: int = 0,
        limit: int = 50,
    ) -> List[AssistantLog]:
        return (
            db.query(AssistantLog)
            .filter(AssistantLog.user_id == user_id)
            .filter(AssistantLog.deleted_at.is_(None))  # noqa
            .options(joinedload(AssistantLog.file))
            .order_by(AssistantLog.created_at.asc())
            .offset(offset)
            .limit(limit)
            .all()
        )

    def count_by_user_id(
        self,
        db: Session,
        *,
        user_id: str,
        offset: int = 0,
        limit: int = 50,
    ) -> int:
        return (
            db.query(AssistantLog)
            .filter(AssistantLog.user_id == user_id)
            .filter(AssistantLog.deleted_at.is_(None))  # noqa
            .order_by(AssistantLog.created_at.asc())
            .offset(offset)
            .limit(limit)
            .count()
        )

    def get_by_file_id(self, db: Session, *, file_id: str) -> List[AssistantLog]:
        return (
            db.query(AssistantLog)
            .filter(AssistantLog.file_id == file_id)
            .filter(AssistantLog.deleted_at.is_(None))  # noqa
            .all()
        )

    def create(self, db: Session, *, obj_in: AssistantLogCreate) -> AssistantLog:
        db_obj = AssistantLog(
            user_id=obj_in.user_id,
            file_id=obj_in.file_id,
            started_at=obj_in.started_at,
            ended_at=obj_in.ended_at,
            deleted_at=obj_in.deleted_at,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(
        self,
        db: Session,
        *,
        id: int,
        obj_in: AssistantLogUpdate,
    ) -> AssistantLog:
        assistant_log: Optional[AssistantLog] = (
            db.query(AssistantLog)
            .filter(AssistantLog.id == id)
            .filter(AssistantLog.deleted_at.is_(None))  # noqa
            .first()
        )
        if assistant_log is None:
            raise Exception

        assistant_log.user_id = obj_in.user_id
        assistant_log.file_id = obj_in.file_id
        assistant_log.started_at = obj_in.started_at
        assistant_log.ended_at = obj_in.ended_at
        assistant_log.deleted_at = obj_in.deleted_at

        db.commit()
        db.refresh(assistant_log)

        return assistant_log


assistant_log = CRUDAssistantLog(AssistantLog)
