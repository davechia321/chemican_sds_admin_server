from typing import Any, List

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.enum import RoleId
from app.models.user import User

router = APIRouter()


@router.get("/", response_model=List[schemas.Company])
def get_companies(
    *,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        companies = crud.company.get_multi(
            db=db,
            skip=0,
            limit=1000,
        )

        # ASSISTANTは企業名が見えないようにする
        if current_user.role_id == RoleId.ASSISTANT:
            for i in range(len(companies)):
                companies[i].name = ""

        return JSONResponse(content=jsonable_encoder(companies))

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Bad Request",
        )
