from typing import Optional, List

from sqlalchemy.orm import Session, joinedload, noload, subqueryload

from app.constant.enum import StatusId
from app.crud.base import CRUDBase
from app.models.assistant_log_assort import AssistantLogAssort
from app.schemas.assistant_log_assort import (
    AssistantLogAssortBase,
    AssistantLogAssortCreate,
    AssistantLogAssortInDB
)


class CRUDAssistantLogAssort(CRUDBase[AssistantLogAssort, AssistantLogAssortBase, AssistantLogAssortCreate]):
    def get_multi_by_sds_id(self, db: Session, *, sds_id: str) -> List[AssistantLogAssortInDB]:
        return (
            db.query(AssistantLogAssort)
            .filter(AssistantLogAssort.sds_id == sds_id)
            .all()
        )

assistant_log_assort = CRUDAssistantLogAssort(AssistantLogAssort)
