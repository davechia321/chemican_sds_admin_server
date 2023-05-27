from typing import Any, List

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud
from app.api import deps
from app.models.user import User
from app.schemas.assistant_log_assort import (
    AssistantLogAssortCreate,
    AssistantLogAssortInDB,
)
from app.plugin.cloud_logger import CloudLogger

router = APIRouter()
cloud_logger = CloudLogger()


@router.post("")
def create_assistant_logs_assort(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_assort_in: AssistantLogAssortCreate,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        crud.assistant_log_assort.create(db=db, obj_in=assistant_log_assort_in)

        db.commit()

        return JSONResponse(content={"data": "更新完了"}, status_code=200)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.get("/{sds_id}", response_model=List[AssistantLogAssortInDB])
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
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
