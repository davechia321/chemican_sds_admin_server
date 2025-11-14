import os
from datetime import datetime
from typing import Any, Optional

from app import crud
from app.api import deps
from app.constant.enum import LanguageId, StatusId
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.assistant_log import AssistantLogCreate
from app.schemas.assistant_log_reanalysis import AssistantLogReanalysisCreate
from app.schemas.base import BaseSchema
from app.schemas.sds import SdsUpdateStatusId
from app.schemas.sds_type import SdsTypeBase, SdsTypeUpdate
from fastapi import APIRouter, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


class CreateSdsTypeResponse(SdsTypeBase):
    pass


class SdsTypeCreateByGcs(BaseSchema):
    detected_language: str
    is_embedded: bool
    resource_name: str
    language_id: Optional[int] = None
    fee: int = 0


class UpdateSdsTypeRequestBodySdsType(BaseSchema):
    id: int
    sds_id: str
    language_id: int
    fee: int
    is_embedded: bool


class UpdateSdsTypeResponse(SdsTypeUpdate):
    sds_type: SdsTypeBase
    pass


class UpdateSdsTypeAndAssistantLogStartRequestBodySdsType(BaseSchema):
    id: int
    sds_id: str
    language_id: int
    fee: int
    is_embedded: bool


class UpdateSdsTypeAndAssistantLogStartResponse(BaseSchema):
    sds_type: SdsTypeBase
    pass


@router.put("/{sds_id}", response_model=UpdateSdsTypeResponse)
def update_sds_type(
    *,
    sds_id: str,
    sds_type_obj: UpdateSdsTypeRequestBodySdsType,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        sds = crud.sds.get_sds(db=db, uuid=sds_id)
        if sds is None or sds.status_id is None:
            return JSONResponse(
                content={"detail": "不正なリクエストです"},
                status_code=400,
            )
        if sds.status_id >= StatusId.ASSORT_DONE:
            return JSONResponse(
                content={"detail": "不正なリクエストです"},
                status_code=400,
            )

        sds_type = crud.sds_type.get_by_sds_id(db=db, sds_id=sds_id)

        if sds_type is None:
            return JSONResponse(
                content={"detail": "不正なリクエストです"},
                status_code=400,
            )

        obj_in = SdsTypeUpdate(
            sds_id=sds_type_obj.sds_id,
            language_id=sds_type_obj.language_id,
            is_embedded=sds_type_obj.is_embedded,
            fee=sds_type_obj.fee,
        )
        sds_type = crud.sds_type.update(db=db, sds_id=sds_id, obj_in=obj_in)

        crud.sds.update_sds_status_id(
            db=db,
            sds_id=sds_id,
            obj_in=SdsUpdateStatusId(status_id=StatusId.ASSORT_DONE),
        )

        db.commit()
        db.refresh(sds_type)

        res = jsonable_encoder({"sds_type": sds_type})
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put(
    "/{sds_id}/assistant/log/start",
    response_model=UpdateSdsTypeAndAssistantLogStartResponse,
)
def update_sds_type_and_assistant_log_start(
    *,
    sds_id: str,
    sds_type_obj: UpdateSdsTypeAndAssistantLogStartRequestBodySdsType,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        sds = crud.sds.get_sds(db=db, uuid=sds_id)
        if sds is None:
            return JSONResponse(
                content={"detail": f"UUID {sds_id} のSDSが見つかりません"},
                status_code=404,
            )
        if sds.status_id is None:
            return JSONResponse(
                content={"detail": "SDSのステータスIDが設定されていません"},
                status_code=400,
            )
        
        # Allow REANALYSIS_REQUEST and REANALYSIS_PROCESSING status
        if sds.status_id >= StatusId.ASSORT_DONE and sds.status_id not in [StatusId.REANALYSIS_REQUEST, StatusId.REANALYSIS_PROCESSING]:
            return JSONResponse(
                content={"detail": "SDSタイプを更新できません: SDSのステータスが仕分け完了以降です"},
                status_code=400,
            )

        sds_type = crud.sds_type.get_by_sds_id(db=db, sds_id=sds_id)

        if sds_type is None:
            return JSONResponse(
                content={"detail": f"UUID {sds_id} のSDSタイプが見つかりません"},
                status_code=404,
            )

        obj_in = SdsTypeUpdate(
            sds_id=sds_type_obj.sds_id,
            language_id=sds_type_obj.language_id,
            is_embedded=sds_type_obj.is_embedded,
            fee=sds_type_obj.fee,
        )
        sds_type = crud.sds_type.update(db=db, sds_id=sds_id, obj_in=obj_in)

        if current_user is None:
            return JSONResponse(
                content={"detail": "ユーザーが見つかりません"},
                status_code=404,
            )

        # Create appropriate log based on status
        if sds.status_id == StatusId.REANALYSIS_REQUEST:
            # Create assistant_log_reanalysis for reanalysis requests
            crud.assistant_log_reanalysis.create(
                db=db,
                obj_in=AssistantLogReanalysisCreate(
                    id=None,
                    sds_id=sds_id,
                    user_id=current_user.uuid,
                    started_at=datetime.now(),
                    ended_at=None,
                    deleted_at=None,
                ),
            )
            # Update status to REANALYSIS_PROCESSING
            crud.sds.update_sds_status_id(
                db=db,
                sds_id=sds_id,
                obj_in=SdsUpdateStatusId(
                    status_id=StatusId.REANALYSIS_PROCESSING),
            )
        else:
            # Create regular assistant_log for normal workflow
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
            # Update status to FIRST_CHECK_PROCESSING
            crud.sds.update_sds_status_id(
                db=db,
                sds_id=sds_id,
                obj_in=SdsUpdateStatusId(
                    status_id=StatusId.FIRST_CHECK_PROCESSING),
            )

        db.commit()
        db.refresh(sds_type)

        res = jsonable_encoder({"sds_type": sds_type})
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
