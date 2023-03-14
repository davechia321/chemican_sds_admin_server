from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud
from app.api import deps
from app.constant.enum import RoleId
from app.models.user import User
from app.schemas.assistant_log_assort import AssistantLogAssortCreate, AssistantLogAssortInDB

router = APIRouter()


@router.post("")
def create_assistant_logs_assort(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_assort_in: AssistantLogAssortCreate,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        assistant_log_assort = crud.assistant_log_assort.create(
            db=db,obj_in=assistant_log_assort_in
        )
        return JSONResponse(content={"data": "更新完了"}, status_code=200)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )

@router.get("/{sds_id}", response_model=List[AssistantLogAssortInDB])
def create_assistant_logs_assort(
    *,
    sds_id: str,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> List[AssistantLogAssortInDB]:
    try:
        assistant_log_assorts = crud.assistant_log_assort.get_multi_by_sds_id(
            db=db, sds_id=sds_id
        )
        return assistant_log_assorts

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )