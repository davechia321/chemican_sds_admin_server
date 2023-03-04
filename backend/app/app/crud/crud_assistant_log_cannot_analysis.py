from typing import Optional, List

from sqlalchemy.orm import Session, joinedload, noload, subqueryload

from app.constant.enum import StatusId
from app.crud.base import CRUDBase
from app.models.assistant_log_cannot_analysis import AssistantLogCannotAnalysis
from app.schemas.assistant_log_cannot_analysis import (
    AssistantLogCannotAnalysisBase,
    AssistantLogCannotAnalysisCreate,
)


class CRUDAssistantLogCannotAnalysis(CRUDBase[AssistantLogCannotAnalysis, AssistantLogCannotAnalysisBase, AssistantLogCannotAnalysisCreate]):
    pass

assistant_log_cannot_analysis = CRUDAssistantLogCannotAnalysis(AssistantLogCannotAnalysis)
