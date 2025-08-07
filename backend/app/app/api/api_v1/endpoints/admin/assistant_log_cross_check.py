from datetime import datetime
from typing import Any, List

from app import crud, schemas
from app.api import deps
from app.constant.enum import StatusId
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.assistant_log import AssistantLogUpdate
from app.schemas.assistant_log_cross_check import AssistantLogCrossCheckUpdate
from app.schemas.assistant_log_cross_check_comment import \
    AssistantLogCrossCheckCommentCreate
from app.schemas.sds import SdsUpdateStatusId
from fastapi import APIRouter, Depends, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


class GetCrossCheckingLogs(BaseModel):
    assistant_log_cross_checks: List[schemas.assistant_log_cross_check.AssistantLogCrossCheckResponse]  # noqa E501
    total: int


class UpdateCrossCheckingLog(BaseModel):
    assistant_log_cross_check: schemas.assistant_log_cross_check.AssistantLogCrossCheckResponse  # noqa E501


class UpdateCrossCheckingLogToAssistantDone(BaseModel):
    assistant_log_cross_check: schemas.assistant_log_cross_check.AssistantLogCrossCheckResponse  # noqa E501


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
        assistant_log_cross_check_list = crud.assistant_log_cross_check.get_by_user_id(  # noqa E501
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
    "/{assistant_log_cross_check_id}/end",
    response_model=UpdateCrossCheckingLog  # noqa E501
)
def update_cross_checking_log_end(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_cross_check_id: int = 0,
    current_user: User = Depends(deps.is_supervisor_and_more),
) -> Any:
    try:
        prev_assistant_log_cross_check = crud.assistant_log_cross_check.get_by_id(  # noqa E501
            db=db,
            id=assistant_log_cross_check_id,
        )
        if prev_assistant_log_cross_check is None:
            print("No Data")
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )
        prev_sds = crud.sds.get_sds(db=db, uuid=prev_assistant_log_cross_check.sds_id)  # noqa E501
        if prev_sds is None:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )
        if prev_sds.status_id >= StatusId.ERROR:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = SdsUpdateStatusId(
            status_id=StatusId.SECOND_CHECK_DONE,
        )
        crud.sds.update_sds_status_id(db=db,  sds_id=prev_sds.uuid, obj_in=obj_in)  # noqa E501
        if prev_sds.revision_group_uuid is None:
            crud.sds.update_revision_group_uuid(db=db, sds_uuid=prev_sds.uuid)

        # if prev_sds.company_id:
        #    crud.sds.apply_revision_copy_fields(db=db, company_id=prev_sds.company_id, target_sds=prev_sds)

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
    "/{assistant_log_cross_check_id}/to_assistant_done",
    response_model=UpdateCrossCheckingLogToAssistantDone  # noqa E501
)
def update_cross_checking_log_to_assistant_done(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_cross_check_id: int = 0,
    current_user: User = Depends(deps.is_supervisor_and_more),
) -> Any:
    try:
        prev_assistant_log_cross_check = crud.assistant_log_cross_check.get_by_id(  # noqa E501
            db=db,
            id=assistant_log_cross_check_id,
        )
        if prev_assistant_log_cross_check is None:
            print("No Data")
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )
        prev_sds = crud.sds.get_sds(db=db, uuid=prev_assistant_log_cross_check.sds_id)  # noqa E501
        if prev_sds is None:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )
        if prev_sds.status_id >= StatusId.ERROR:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = SdsUpdateStatusId(
            status_id=StatusId.FIRST_CHECK_DONE,
        )
        crud.sds.update_sds_status_id(db=db, sds_id=prev_sds.uuid, obj_in=obj_in)  # noqa E501

        # assistant_log_cross_checkを削除
        assistant_log_cross_check = crud.assistant_log_cross_check.delete(
            db=db,
            id=assistant_log_cross_check_id,
        )

        db.commit()

        res = jsonable_encoder({
            "assistant_log_cross_check": assistant_log_cross_check,
        })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.put(
    "/{assistant_log_cross_check_id}/to_assistant_checking", response_model=UpdateCrossCheckingLog  # noqa E501
)
def update_cross_checking_log_to_assistant_checking(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_cross_check_id: int = 0,
    assistant_log_cross_check_comment_in: AssistantLogCrossCheckCommentCreate,
    current_user: User = Depends(deps.is_supervisor_and_more),
) -> Any:
    try:
        prev_assistant_log_cross_check = crud.assistant_log_cross_check.get_by_id(  # noqa E501
            db=db,
            id=assistant_log_cross_check_id,
        )
        if prev_assistant_log_cross_check is None:
            print("No Data")
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )
        prev_sds = crud.sds.get_sds(db=db, uuid=prev_assistant_log_cross_check.sds_id)  # noqa E501
        if prev_sds is None:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )
        if prev_sds.status_id >= StatusId.ERROR:
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = SdsUpdateStatusId(
            status_id=StatusId.FIRST_CHECK_PROCESSING,
        )
        crud.sds.update_sds_status_id(db=db, sds_id=prev_sds.uuid, obj_in=obj_in)  # noqa E501

        # assistant_log_cross_checkを削除
        assistant_log_cross_check = crud.assistant_log_cross_check.delete(
            db=db,
            id=assistant_log_cross_check_id,
        )

        # assistant_logのended_atを更新
        assistant_logs = crud.assistant_log.get_by_sds_id(db=db, sds_id=prev_sds.uuid)  # noqa E501
        for assistant_log in assistant_logs:
            obj_in_assistant_log = AssistantLogUpdate(
                id=assistant_log.id,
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
        crud.assistant_log_cross_check_comment.create(
            db=db, obj_in=assistant_log_cross_check_comment_in)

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
