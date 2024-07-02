from app.crud.base import CRUDBase
from sqlalchemy.orm import Session
from typing import List

from app.models.assistant_log_reconfirmation import AssistantLogReconfirmation
from app.schemas.assistant_log_reconfirmation import (
    AssistantLogReconfirmationBase,
    AssistantLogReconfirmationCreate,
)


class CRUDAssistantLogReconfirmation(
    CRUDBase[
        AssistantLogReconfirmation,
        AssistantLogReconfirmationBase,
        AssistantLogReconfirmationCreate,
    ]
):
    def find_by_sds_id(self, db: Session, *, sds_id: str) -> List[AssistantLogReconfirmation]:
        return (
            db.query(AssistantLogReconfirmation)
            .filter(AssistantLogReconfirmation.sds_id == sds_id)
            .order_by(AssistantLogReconfirmation.created_at.asc())
            .all()
        )


assistant_log_reconfirmation = CRUDAssistantLogReconfirmation(
    AssistantLogReconfirmation
)
