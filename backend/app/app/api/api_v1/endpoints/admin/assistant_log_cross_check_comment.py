from typing import List

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud
from app.api import deps
from app.models.user import User
from app.schemas.assistant_log_cross_check_comment import AssistantLogCrossCheckCommentResponse  # noqa E501

from app.plugin.cloud_logger import CloudLogger

router = APIRouter()
cloud_logger = CloudLogger()


@router.get("/{sds_id}", response_model=List[AssistantLogCrossCheckCommentResponse])  # noqa E501
def get_assistant_logs_cross_check_comment(
    *,
    sds_id: str,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_assistant_and_more),
):
    try:
        assistant_log_cross_check_comments = crud.assistant_log_cross_check_comment.get_multi_by_sds_id(  # noqa E501
            db=db, sds_id=sds_id
        )
        return assistant_log_cross_check_comments

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
