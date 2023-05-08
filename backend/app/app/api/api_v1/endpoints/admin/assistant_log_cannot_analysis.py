from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud
from app.api import deps
from app.models.user import User
from app.schemas.assistant_log_cannot_analysis import AssistantLogCannotAnalysisCreate

router = APIRouter()


@router.post("")
def create_assistant_logs_cannot_analysis(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_cannot_analysis_in: AssistantLogCannotAnalysisCreate,
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        crud.assistant_log_cannot_analysis.create(
            db=db,obj_in=assistant_log_cannot_analysis_in
        )

        db.commit()

        return JSONResponse(content={"data": "更新完了"}, status_code=200)

    except Exception as e:
        db.rollback()
        print(e)
        return JSONResponse(
            status_code=400, content="Bad Request",
        )
