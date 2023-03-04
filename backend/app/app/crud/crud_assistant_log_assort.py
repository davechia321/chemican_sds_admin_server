from typing import Optional, List

from sqlalchemy.orm import Session, joinedload, noload, subqueryload

from app.constant.enum import StatusId
from app.crud.base import CRUDBase
from app.models.assistant_log_assort import AssistantLogAssort
from app.schemas.assistant_log_assort import (
    AssistantLogAssortBase,
    AssistantLogAssortCreate,
)


class CRUDAssistantLogAssort(CRUDBase[AssistantLogAssort, AssistantLogAssortBase, AssistantLogAssortCreate]):
    pass

assistant_log_assort = CRUDAssistantLogAssort(AssistantLogAssort)
