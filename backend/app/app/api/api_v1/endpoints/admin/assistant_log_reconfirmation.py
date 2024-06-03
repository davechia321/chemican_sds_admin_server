from typing import Any

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.enum import StatusId
from app.models.user import User
from app.schemas.assistant_log_reconfirmation import (
    AssistantLogReconfirmationCreate,
    AssistantLogReconfirmationRequest,
)
from app.plugin.cloud_logger import CloudLogger
from app.schemas.sds import SdsUpdateStatusId

router = APIRouter()
cloud_logger = CloudLogger()


class CreateAssistantLogsReconfirmation(schemas.base.BaseModel):
    data: str


# SDSのステータスを要確認に変更し、変更履歴を格納する
@router.post("", response_model=CreateAssistantLogsReconfirmation)
def create_assistant_logs_reassistant_log_reconfirmation(
    *,
    db: Session = Depends(deps.get_db),
    request_param: AssistantLogReconfirmationRequest,
    _: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(db=db, uuid=request_param.sds_id)
        if prev_sds is None:
            return JSONResponse(status_code=400, content="Bad Request")

        crud.sds.update_sds_status_id(
            db=db,
            sds_id=prev_sds.uuid,
            obj_in=SdsUpdateStatusId(status_id=StatusId.ERROR_RECONFIRMATION),
        )

        crud.assistant_log_reconfirmation.create(
            db=db,
            obj_in=AssistantLogReconfirmationCreate(
                user_id=request_param.user_id,
                sds_id=request_param.sds_id,
                comment=request_param.comment,
            ),
        )

        db.commit()

        return JSONResponse(content={"detail": "更新完了"}, status_code=200)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
