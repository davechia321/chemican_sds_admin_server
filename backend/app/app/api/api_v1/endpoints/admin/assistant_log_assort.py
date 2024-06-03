from typing import Any, List

from app import crud, schemas
from app.api import deps
from app.constant.enum import StatusId
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.assistant_log_assort import AssistantLogAssortCreate
from app.schemas.sds import SdsUpdateStatusId
from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


class CreateAssistantLogsAssort(schemas.base.BaseModel):
    data: str


@router.post("", response_model=CreateAssistantLogsAssort)
def create_assistant_logs_assort(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_assort_in: AssistantLogAssortCreate,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.assistant_log_assort.create(db=db, obj_in=assistant_log_assort_in)

        sds = crud.sds.get_sds(
            db=db, uuid=assistant_log_assort_in.sds_id, has_assistant_log=True
        )
        if sds is None:
            return JSONResponse(content={"detail": "不正なリクエストです"}, status_code=400)  # noqa E501
        if sds.status_id is None or sds.status_id >= StatusId.FIRST_CHECK_DONE:
            return JSONResponse(content={"detail": "分析済みのSDSです"}, status_code=400)  # noqa E501

        for log in sds.assistant_logs:
            crud.assistant_log.delete(db=db, id=log.id)

        crud.sds.update_sds_status_id(
            db=db, sds_id=sds.uuid, obj_in=SdsUpdateStatusId(status_id=StatusId.ASSORT)  # noqa E501
        )

        db.commit()

        return JSONResponse(content={"detail": "更新完了"}, status_code=200)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get(
    "/{sds_id}",
    response_model=List[schemas.assistant_log_assort.AssistantLogAssortResponse],  # noqa E501
)
def get_assistant_logs_assort(
    *,
    sds_id: str,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_assistant_and_more),
):
    try:
        assistant_log_assorts = crud.assistant_log_assort.get_multi_by_sds_id(
            db=db, sds_id=sds_id
        )
        return assistant_log_assorts

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
