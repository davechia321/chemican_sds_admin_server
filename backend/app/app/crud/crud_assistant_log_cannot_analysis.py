from datetime import datetime
from typing import List, Optional

from app.crud.base import CRUDBase
from app.models.assistant_log_cannot_analysis import AssistantLogCannotAnalysis
from app.schemas.assistant_log_cannot_analysis import (
    AssistantLogCannotAnalysisBase, AssistantLogCannotAnalysisCreate)
from sqlalchemy.orm import Session, joinedload, noload, subqueryload


class CRUDAssistantLogCannotAnalysis(CRUDBase[AssistantLogCannotAnalysis, AssistantLogCannotAnalysisBase, AssistantLogCannotAnalysisCreate]):
    def delete(self, db: Session, *, id: int) -> AssistantLogCannotAnalysis:
        assistant_log: Optional[AssistantLogCannotAnalysis] = (
            db.query(AssistantLogCannotAnalysis)
            .filter(AssistantLogCannotAnalysis.id == id)
            .filter(AssistantLogCannotAnalysis.deleted_at.is_(None))  # noqa
            .first()
        )
        if assistant_log is None:
            raise Exception

        assistant_log.deleted_at = datetime.utcnow()

        db.flush()

        return assistant_log

assistant_log_cannot_analysis = CRUDAssistantLogCannotAnalysis(AssistantLogCannotAnalysis)
