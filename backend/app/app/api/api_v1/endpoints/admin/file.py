from typing import Any, Optional, List

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query,
)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud
from app.api import deps
from app.constant.enum import RoleId, StatusId
from app.models.user import User

router = APIRouter()


@router.get("/")
def get_files(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = Query(None),
    page: Optional[int] = Query(None),
    status_id_list: Optional[List[int]] = Query(None),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        if limit is None:
            limit = 15
        if page is None:
            page = 0
        if status_id_list is None:
            status_id_list = [
                StatusId.PROCESSING,
                StatusId.ANALIZED,
                StatusId.ASSISTANT_CHECKING,
                StatusId.PROCESSED,
                StatusId.COMPLETED,
                StatusId.ERROR,
            ]
        if current_user.role_id == RoleId.ASSISTANT:
            limit = 15
            page = 0

        files = crud.file.get_files(
            db=db,
            skip=page * limit,
            limit=limit,
        )

        res = jsonable_encoder(
            {
                "files": files,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
