

from app.crud.base import CRUDBase
from app.models.assistant_log_cannot_analysis import AssistantLogCannotAnalysis
from app.schemas.assistant_log_cannot_analysis import (
    AssistantLogCannotAnalysisBase,
    AssistantLogCannotAnalysisCreate,
)


class CRUDAssistantLogCannotAnalysis(CRUDBase[AssistantLogCannotAnalysis, AssistantLogCannotAnalysisBase, AssistantLogCannotAnalysisCreate]):
    pass

assistant_log_cannot_analysis = CRUDAssistantLogCannotAnalysis(AssistantLogCannotAnalysis)
