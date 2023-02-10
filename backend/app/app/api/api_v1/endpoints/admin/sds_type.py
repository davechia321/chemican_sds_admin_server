from typing import Any

from app import crud
from app.api import deps
from app.constant.enum import RoleId
from app.models.user import User
from app.schemas.sds_type import SdsTypeUpdate
from fastapi import (
    APIRouter,
    Body,
    Depends,
    HTTPException,
)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

router = APIRouter()


class UpdateSdsTypeSdsType(BaseModel):
    id: int
    sds_id: str
    language_id: int
    fee: int
    is_embedded: bool


class UpdateSdsType(BaseModel):
    sds_type: UpdateSdsTypeSdsType


@router.put("/{sds_id}", response_model=UpdateSdsTypeSdsType)
def update_sds_type(
    *,
    sds_id: str,
    language_id: int = Body(default=""),
    fee: int = Body(default=0),
    is_embedded: bool = Body(default=False),
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        sds_type = crud.sds_type.get_by_sds_id(db=db, sds_id=sds_id)
        if sds_type is None:
            return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)

        # Admin以外はfeeをupdateできないようにする
        if current_user.role_id < RoleId.ADMIN:
            fee = sds_type.fee

        obj_in = SdsTypeUpdate(
            sds_id=sds_id, language_id=language_id, is_embedded=is_embedded, fee=fee,
        )
        sds_type = crud.sds_type.update(db=db, sds_id=sds_id, obj_in=obj_in)

        res = jsonable_encoder({"sds_type": sds_type})
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )
