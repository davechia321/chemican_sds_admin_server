from typing import List

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.assistant_log_cross_check_comment import AssistantLogCrossCheckComment  # noqa E501
from app.schemas.assistant_log_cross_check_comment import (
    AssistantLogCrossCheckCommentBase,
    AssistantLogCrossCheckCommentCreate,
)


class CRUDAssistantLogCrossCheckComment(
    CRUDBase[AssistantLogCrossCheckComment,
             AssistantLogCrossCheckCommentBase,
             AssistantLogCrossCheckCommentCreate,
             ]
):
    def get_multi_by_sds_id(
        self,
        db: Session,
        *,
        sds_id: str,
    ) -> List[AssistantLogCrossCheckComment]:
        return (
            db.query(AssistantLogCrossCheckComment)
            .filter(AssistantLogCrossCheckComment.sds_id == sds_id)
            .all()
        )


assistant_log_cross_check_comment = CRUDAssistantLogCrossCheckComment(
    AssistantLogCrossCheckComment)
