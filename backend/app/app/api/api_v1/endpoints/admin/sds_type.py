import os
from datetime import datetime
from typing import Any, Optional

from app import crud
from app.api import deps
from app.constant.enum import LanguageId, StatusId
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.assistant_log import AssistantLogCreate
from app.schemas.sds import SdsUpdateStatusId
from app.schemas.sds_type import SdsTypeUpdate
from fastapi import APIRouter, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt
from pydantic import BaseModel
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


class SdsTypeCreateByGcs(BaseModel):
    detected_language: str
    is_embedded: bool
    resource_name: str
    language_id: Optional[int] = None
    fee: int = 0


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
        access_payload = {
            "token_type": "access_token",
            "project": os.environ["PROJECT_NAME"],
        }
        access_token = jwt.encode(
            access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
        )

        if authorization.credentials != access_token:
            return JSONResponse(content={"data": "トークン不一致です"}, status_code=401)

        resource_name = sds_type_obj.resource_name
        file_name = os.path.basename(resource_name)
        timestamp, name = file_name.split(".", 1)
        timestamp = int(timestamp)

        sds = crud.sds.get_sds_by_timestamp_and_replaced_name(
            db=db, timestamp=timestamp, replaced_name=name
        )
        if sds is None:
            return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)
        if sds.status_id >= StatusId.ASSORT_DONE:
            return JSONResponse(content={"data": "仕分け完了済みのSDSです"}, status_code=400)
        # 単価を確定する
        language_id = LanguageId.from_name(name=sds_type_obj.detected_language).value

        if (
            language_id == LanguageId.JA and sds_type_obj.is_embedded is True
        ):  # 日本語かつコピペ可能な場合
            fee = 250
        elif (
            language_id == LanguageId.JA and sds_type_obj.is_embedded is False
        ):  # 日本語かつコピペ不可能な場合
            fee = 250
        elif (
            language_id == LanguageId.EN and sds_type_obj.is_embedded is True
        ):  # 英語かつコピペ可能な場合
            fee = 250
        elif (
            language_id == LanguageId.EN and sds_type_obj.is_embedded is False
        ):  # 英語かつコピペ不可能な場合
            fee = 250
        else:
            fee = 0

        sds_type = crud.sds_type.get_by_sds_id(db=db, sds_id=sds.uuid)
        sds_type_obj.fee = fee
        sds_type_obj.language_id = language_id

        if sds_type is None:
            return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)

        # 日本語か英語の場合は、SDSのステータスをASSORT_DONEに変更する
        if language_id == LanguageId.JA or language_id == LanguageId.EN:
            crud.sds.update_sds_status_id(
                db=db,
                sds_id=sds.uuid,
                obj_in=SdsUpdateStatusId(status_id=StatusId.ASSORT_DONE),
            )

        obj_in = SdsTypeUpdate(
            sds_id=sds.uuid,
            language_id=sds_type_obj.language_id,
            is_embedded=sds_type_obj.is_embedded,
            fee=sds_type_obj.fee,
        )
        sds_type = crud.sds_type.update(db=db, sds_id=sds.uuid, obj_in=obj_in)

        db.commit()

        return None

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put("/{sds_id}", response_model=UpdateSdsTypeSdsType)
def update_sds_type(
    *,
    sds_id: str,
    sds_type_obj: UpdateSdsTypeSdsType,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        sds = crud.sds.get_sds(db=db, uuid=sds_id)
        if sds is None or sds.status_id is None:
            return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)
        if sds.status_id >= StatusId.ASSORT_DONE:
            return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)

        sds_type = crud.sds_type.get_by_sds_id(db=db, sds_id=sds_id)

        if sds_type is None:
            return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)

        obj_in = SdsTypeUpdate(
            sds_id=sds_type_obj.sds_id,
            language_id=sds_type_obj.language_id,
            is_embedded=sds_type_obj.is_embedded,
            fee=sds_type_obj.fee,
        )
        sds_type = crud.sds_type.update(db=db, sds_id=sds_id, obj_in=obj_in)

        crud.sds.update_sds_status_id(
            db=db, sds_id=sds_id, obj_in=SdsUpdateStatusId(status_id=StatusId.ASSORT_DONE)
        )

        db.commit()

        res = jsonable_encoder({"sds_type": sds_type})
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put("/{sds_id}/assistant/log/start", response_model=UpdateSdsTypeSdsType)
def update_sds_type_and_assistant_log_start(
    *,
    sds_id: str,
    sds_type_obj: UpdateSdsTypeSdsType,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        sds = crud.sds.get_sds(db=db, uuid=sds_id)
        if sds is None or sds.status_id is None:
            return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)
        if sds.status_id >= StatusId.ASSORT_DONE:
            return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)

        sds_type = crud.sds_type.get_by_sds_id(db=db, sds_id=sds_id)

        if sds_type is None:
            return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)

        obj_in = SdsTypeUpdate(
            sds_id=sds_type_obj.sds_id,
            language_id=sds_type_obj.language_id,
            is_embedded=sds_type_obj.is_embedded,
            fee=sds_type_obj.fee,
        )
        sds_type = crud.sds_type.update(db=db, sds_id=sds_id, obj_in=obj_in)

        crud.assistant_log.create(
            db=db,
            obj_in=AssistantLogCreate(
                id=None,
                sds_id=sds_id,
                user_id=current_user.uuid,
                started_at=datetime.now(),
                ended_at=None,
                deleted_at=None,
            ),
        )

        crud.sds.update_sds_status_id(
            db=db,
            sds_id=sds_id,
            obj_in=SdsUpdateStatusId(status_id=StatusId.FIRST_CHECK_PROCESSING),
        )

        db.commit()

        res = jsonable_encoder({"sds_type": sds_type})
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
