from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud
from app.api import deps
from app.constant.enum import RoleId
from app.models.user import User
from app.schemas.assistant_log_cannot_analysis import AssistantLogCannotAnalysisCreate

router = APIRouter()


@router.post("/")
def create_assistant_logs_cannot_analysis(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_cannot_analysis_in: AssistantLogCannotAnalysisCreate,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        assistant_log_cannot_analysis = crud.assistant_log_cannot_analysis.create(
            db=db,obj_in=assistant_log_cannot_analysis_in
        )
        return JSONResponse(jsonable_encoder(assistant_log_cannot_analysis))

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )
