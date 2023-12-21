from typing import Any

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.models.user import User
from app.schemas.assistant_log_cannot_analysis import AssistantLogCannotAnalysisCreate  # noqa E501
from app.plugin.cloud_logger import CloudLogger

router = APIRouter()
cloud_logger = CloudLogger()


class CreateAssistantLogsCannotAnalysis(schemas.base.BaseModel):
    data: str


@router.post("", response_model=CreateAssistantLogsCannotAnalysis)
def create_assistant_logs_cannot_analysis(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_cannot_analysis_in: AssistantLogCannotAnalysisCreate,
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        crud.assistant_log_cannot_analysis.create(
            db=db, obj_in=assistant_log_cannot_analysis_in
        )

        db.commit()

        return JSONResponse(content={"data": "更新完了"}, status_code=200)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
