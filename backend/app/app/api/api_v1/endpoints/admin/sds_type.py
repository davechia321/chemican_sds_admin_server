import os
from jose import jwt
from typing import Any, Optional

from app import crud
from app.api import deps
from app.constant.enum import RoleId, LanguageId
from app.models.user import User
from app.schemas.sds_type import SdsTypeUpdate, SdsTypeCreate
from fastapi import (
    APIRouter,
    Body,
    Depends,
    HTTPException,
)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from pydantic import BaseModel
from sqlalchemy.orm import Session

router = APIRouter()


class SdsTypeCreateByGcs(BaseModel):
    detected_language: str
    is_embedded: bool
    resource_name: str
    language_id: Optional[int] = None
    fee: Optional[int] = 0


class UpdateSdsTypeSdsType(BaseModel):
    id: int
    sds_id: str
    language_id: int
    fee: int
    is_embedded: bool


class UpdateSdsType(BaseModel):
    sds_type: UpdateSdsTypeSdsType


@router.post("/", response_model=None)
def create_sds_type(
    *,
    sds_type_obj: SdsTypeCreateByGcs,
    authorization: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
    db: Session = Depends(deps.get_db),
) -> Any:
    try:
        access_payload = {"token_type": "access_token", "project": os.environ["PROJECT_NAME"]}
        access_token = jwt.encode(
            access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
        )

        if authorization.credentials != access_token:
            return JSONResponse(content={"data": "トークン不一致です"}, status_code=400)

        sds = crud.sds.get_sds_by_resource_name(db=db, resource_name=sds_type_obj.resource_name)
        if sds is None:
            return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)
        
        # Task: 日本語、英語以外はの場合は、SDSのstatus_idを変更する

        # feeは仮で0を入れている
        sds_type = crud.sds_type.get_by_sds_id(db=db, sds_id=sds.uuid)
        sds_type_obj.fee = 0
        sds_type_obj.language_id = LanguageId.from_name(name=sds_type_obj.detected_language).value

        if sds_type is None:
            obj_in = SdsTypeCreate(
                sds_id=sds.uuid,
                language_id=sds_type_obj.language_id,
                is_embedded=sds_type_obj.is_embedded,
                fee=sds_type_obj.fee,
            )
            sds_type = crud.sds_type.create(db=db, obj_in=obj_in)

        else:
            obj_in = SdsTypeUpdate(
                sds_id=sds.uuid,
                language_id=sds_type_obj.language_id,
                is_embedded=sds_type_obj.is_embedded,
                fee=sds_type_obj.fee,
            )
            sds_type = crud.sds_type.update(db=db, sds_id=sds.uuid, obj_in=obj_in)

        res = jsonable_encoder({"sds_type": sds_type})
        return None

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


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
