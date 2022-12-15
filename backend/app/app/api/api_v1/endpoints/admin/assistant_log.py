from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud
from app.api import deps
from app.constant.enum import RoleId
from app.models.user import User

router = APIRouter()


@router.get("/{user_id}")
def get_assistant_files(
    *,
    db: Session = Depends(deps.get_db),
    user_id: str = "",
    offset: int = Query(default=0),
    limit: int = Query(default=50),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        # Assistantユーザーが他のユーザーの情報を閲覧しようとしたらエラーになる
        if current_user.role_id <= RoleId.ASSISTANT and current_user.uuid != user_id:
            return JSONResponse(
                status_code=403,
                content={"message": "Not Authenticated"},
            )

        assistant_log_list = crud.assistant_log.get_by_user_id(
            db=db, user_id=user_id, offset=offset, limit=limit
        )

        res = jsonable_encoder(
            {
                "assistant_logs": assistant_log_list,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.get("/{user_id}/count")
def get_assistant_files_count(
    *,
    db: Session = Depends(deps.get_db),
    user_id: str = "",
    offset: int = Query(default=0),
    limit: int = Query(default=50),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        # Assistantユーザーが他のユーザーの情報を閲覧しようとしたらエラーになる
        if current_user.role_id <= RoleId.ASSISTANT and current_user.uuid != user_id:
            return JSONResponse(
                status_code=403,
                content={"message": "Not Authenticated"},
            )

        result = crud.assistant_log.count_by_user_id(
            db=db, user_id=user_id, offset=offset, limit=limit
        )

        res = jsonable_encoder(
            {
                "total": result,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
