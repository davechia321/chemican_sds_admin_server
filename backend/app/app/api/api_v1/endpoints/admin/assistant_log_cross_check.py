from datetime import datetime
from typing import Any, List, Optional

from fastapi import APIRouter, Depends, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app import crud
from app.api import deps
from app.constant.enum import StatusId
from app.models.user import User
from app.schemas.assistant_log_cross_check import AssistantLogCrossCheckUpdate
from app.schemas.assistant_log import AssistantLogUpdate
from app.schemas.assistant_log_cross_check_comment import AssistantLogCrossCheckCommentCreate
from app.schemas.sds import SdsUpdateStatusId
from app.plugin.cloud_logger import CloudLogger

router = APIRouter()
cloud_logger = CloudLogger()


class GetCrossCheckingLogsUnitSdsProductSection3Cas(BaseModel):
    id: int
    cas_number: str
    sds_id: str
    sds_section3_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetCrossCheckingLogsUnitSdsProductSection3(BaseModel):
    id: int
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    sds_id: str
    sds_product_id: str
    sds_section3_cas_list: List[GetCrossCheckingLogsUnitSdsProductSection3Cas]


class GetCrossCheckingLogsUnitSdsProduct(BaseModel):
    id: int
    name: str
    sds_id: str
    sds_section3_list: List[GetCrossCheckingLogsUnitSdsProductSection3]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetCrossCheckingLogsUnitSds(BaseModel):
    id: int
    uuid: str
    name: str
    note: str
    status_id: int
    timestamp: int
    updated_by: str
    company_id: str
    published_at: Optional[datetime]
    revised_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]
    sds_products: List[GetCrossCheckingLogsUnitSdsProduct]
    assistant_logs: List[GetCrossCheckingLogsUnitSdsProduct]


class GetCrossCheckingLogsUnitUser(BaseModel):
    uuid: str
    email: str
    name: str


class GetCrossCheckingLogsUnit(BaseModel):
    id: int
    sds_id: str
    user_id: str
    started_at: Optional[datetime]
    ended_at: Optional[datetime]
    user: GetCrossCheckingLogsUnitUser
    sds: GetCrossCheckingLogsUnitSds
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetCrossCheckingLogs(BaseModel):
    assistant_log_cross_checks: List[GetCrossCheckingLogsUnit]
    total: int


class UpdateCrossCheckingLogLog(BaseModel):
    id: int
    sds_id: str
    user_id: str
    started_at: Optional[datetime]
    ended_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class UpdateCrossCheckingLog(BaseModel):
    assistant_log_cross_check: UpdateCrossCheckingLogLog


@router.get("/{user_id}", response_model=GetCrossCheckingLogs)
def get_cross_checking_logs(
    *,
    db: Session = Depends(deps.get_db),
    user_id: str = "",
    page: int = Query(default=0),
    limit: int = Query(default=50),
    status_id_list: List[int] = Query(default=[]),
    show_deleted_sds: bool = Query(default=False),
    current_user: User = Depends(deps.is_supervisor_and_more),
    auth_user: User = Depends(deps.is_auth),
) -> Any:
    try:
        assistant_log_cross_check_list = crud.assistant_log_cross_check.get_by_user_id(
            db=db,
            user_id=user_id,
            offset=page * limit,
            limit=limit,
            status_id_list=status_id_list,
            show_deleted_sds=show_deleted_sds,
        )

        total = crud.assistant_log_cross_check.count_by_user_id(
            db=db,
            user_id=user_id,
            status_id_list=status_id_list,
            show_deleted_sds=show_deleted_sds,
        )

        res = jsonable_encoder(
            {
                "assistant_log_cross_checks": assistant_log_cross_check_list,
                "total": total,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.put(
    "/{assistant_log_cross_check_id}/end", response_model=UpdateCrossCheckingLog
)
def update_cross_checking_log_end(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_cross_check_id: int = 0,
    current_user: User = Depends(deps.is_supervisor_and_more),
) -> Any:
    try:
        prev_assistant_log_cross_check = crud.assistant_log_cross_check.get_by_id(
            db=db,
            id=assistant_log_cross_check_id,
        )
        if prev_assistant_log_cross_check is None:
            print("No Data")
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )
        prev_sds = crud.sds.get_sds(db=db, uuid=prev_assistant_log_cross_check.sds_id)
        if prev_sds is None:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )
        if prev_sds.status_id >= StatusId.PROCESSED:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = SdsUpdateStatusId(
            status_id=StatusId.CROSSCHECK_DONE,
        )
        crud.sds.update_sds_status_id(db=db,  sds_id=prev_sds.uuid, obj_in=obj_in)

        obj_in_assistant_log_cross_check = AssistantLogCrossCheckUpdate(
            id=assistant_log_cross_check_id,
            started_at=prev_assistant_log_cross_check.started_at,
            ended_at=datetime.now(),
            user_id=prev_assistant_log_cross_check.user_id,
            sds_id=prev_assistant_log_cross_check.sds_id,
            deleted_at=None,
        )

        assistant_log_cross_check = crud.assistant_log_cross_check.update(
            db=db,
            id=assistant_log_cross_check_id,
            obj_in=obj_in_assistant_log_cross_check,
        )

        db.commit()

        res = jsonable_encoder(
            {
                "assistant_log_cross_check": assistant_log_cross_check,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.put(
    "/{assistant_log_cross_check_id}/to_assistant_done", response_model=UpdateCrossCheckingLog
)
def update_cross_checking_log_to_assistant_done(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_cross_check_id: int = 0,
    current_user: User = Depends(deps.is_supervisor_and_more),
) -> Any:
    try:
        prev_assistant_log_cross_check = crud.assistant_log_cross_check.get_by_id(
            db=db,
            id=assistant_log_cross_check_id,
        )
        if prev_assistant_log_cross_check is None:
            print("No Data")
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )
        prev_sds = crud.sds.get_sds(db=db, uuid=prev_assistant_log_cross_check.sds_id)
        if prev_sds is None:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )
        if prev_sds.status_id >= StatusId.PROCESSED:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = SdsUpdateStatusId(
            status_id=StatusId.ASSISTANT_DONE,
        )
        crud.sds.update_sds_status_id(db=db, sds_id=prev_sds.uuid, obj_in=obj_in)

        # assistant_log_cross_checkを削除
        assistant_log_cross_check = crud.assistant_log_cross_check.delete(
            db=db,
            id=assistant_log_cross_check_id,
        )
        
        db.commit()

        res = jsonable_encoder(
            {
                "assistant_log_cross_check": assistant_log_cross_check,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.put(
    "/{assistant_log_cross_check_id}/to_assistant_checking", response_model=UpdateCrossCheckingLog
)
def update_cross_checking_log_to_assistant_checking(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_cross_check_id: int = 0,
    assistant_log_cross_check_comment_in: AssistantLogCrossCheckCommentCreate,
    current_user: User = Depends(deps.is_supervisor_and_more),
) -> Any:
    try:
        prev_assistant_log_cross_check = crud.assistant_log_cross_check.get_by_id(
            db=db,
            id=assistant_log_cross_check_id,
        )
        if prev_assistant_log_cross_check is None:
            print("No Data")
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )
        prev_sds = crud.sds.get_sds(db=db, uuid=prev_assistant_log_cross_check.sds_id)
        if prev_sds is None:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )
        if prev_sds.status_id >= StatusId.PROCESSED:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = SdsUpdateStatusId(
            status_id=StatusId.ASSISTANT_CHECKING,
        )
        crud.sds.update_sds_status_id(db=db, sds_id=prev_sds.uuid, obj_in=obj_in)

        # assistant_log_cross_checkを削除
        assistant_log_cross_check = crud.assistant_log_cross_check.delete(
            db=db,
            id=assistant_log_cross_check_id,
        )
        
        # assistant_logのended_atを更新
        assistant_logs = crud.assistant_log.get_by_sds_id(db=db, sds_id=prev_sds.uuid)
        for assistant_log in assistant_logs:
            obj_in_assistant_log = AssistantLogUpdate(
                id=assistant_log.id,
                user_id=assistant_log.user_id,
                sds_id=assistant_log.sds_id,
                started_at=assistant_log.started_at,
                ended_at=None,
                deleted_at=None,
            )

            assistant_log_cross_check = crud.assistant_log.update(
                db=db,
                id=assistant_log.id,
                obj_in=obj_in_assistant_log,
            )

        # assistant_log_cross_check_commentを作成
        assistant_log_cross_check_comment_in.assistant_log_cross_check_id = int(assistant_log_cross_check_id)
        crud.assistant_log_cross_check_comment.create(db=db, obj_in=assistant_log_cross_check_comment_in)

        db.commit()

        res = jsonable_encoder(
            {
                "assistant_log_cross_check": assistant_log_cross_check,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )