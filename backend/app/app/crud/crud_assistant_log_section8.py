from typing import List

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.assistant_log_section8 import AssistantLogSection8
from app.schemas.assistant_log_section8 import (
    AssistantLogSection8Base,
    AssistantLogSection8Create,
)


class CRUDAssistantLogSection8(
    CRUDBase[AssistantLogSection8, AssistantLogSection8Base, AssistantLogSection8Create]
):
    def get_by_sds_uuid_and_user_id(
        self, db: Session, *, user_id: str, sds_uuid: str
    ) -> List[AssistantLogSection8]:
        data = (
            db.query(AssistantLogSection8)
            .filter(AssistantLogSection8.user_id == user_id)
            .filter(AssistantLogSection8.sds_id == sds_uuid)
            .filter(AssistantLogSection8.deleted_at.is_(None))  # noqa
            .all()
        )
        return data

    def create(
        self, db: Session, *, obj_in: AssistantLogSection8Create
    ) -> AssistantLogSection8:
        db_obj = AssistantLogSection8(
            user_id=obj_in.user_id,
            sds_id=obj_in.sds_id,
            started_at=obj_in.started_at,
            ended_at=obj_in.ended_at,
            deleted_at=obj_in.deleted_at,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj


assistant_log_section8 = CRUDAssistantLogSection8(AssistantLogSection8)
