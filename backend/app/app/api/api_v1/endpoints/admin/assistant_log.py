from datetime import datetime
from typing import Any, List

from app import crud, schemas
from app.api import deps
from app.constant.enum import RoleId, StatusId
from app.core.config import settings
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.assistant_log import AssistantLogUpdate
from app.schemas.assistant_log_cross_check import AssistantLogCrossCheckCreate
from app.schemas.sds import SdsUpdateStatusId
from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


class UpdateAdminSdsAssistantLogEndResponse(schemas.base.BaseSchema):
    assistant_log: schemas.assistant_log.AssistantLogResponse


class GetAssistantFiles(schemas.base.BaseSchema):
    assistant_logs: List[schemas.assistant_log.AssistantLogResponse]
    total: int


class GetAssistantFilesCount(schemas.base.BaseSchema):
    total: int


@router.get("/{user_id}", response_model=GetAssistantFiles)
async def get_assistant_files(
    *,
    db: Session = Depends(deps.get_db),
    user_id: str = "",
    page: int = Query(default=0),
    limit: int = Query(default=50),
    status_id_list: List[int] = Query(default=None),
    show_deleted_sds: bool = Query(default=False),
    current_user: User = Depends(deps.is_assistant_and_more),
    okta_user=Depends(deps.get_okta_user),
) -> Any:
    try:
        is_admin = await deps.is_group_user(
            group_id_list=[*settings.OKTA_GROUP_ID_ADMIN],
            user_id=okta_user.get("uid", "")
        )
        # Assistantユーザーが他のユーザーの情報を閲覧しようとしたらエラーになる
        if is_admin is False and current_user.uuid != user_id:  # noqa E501
            return JSONResponse(
                status_code=403, content={"message": "Not Authenticated"},
            )

        # Convert None to default list
        if status_id_list is None:
            status_id_list = StatusId.to_list()

        # Apply pagination after merge
        total_assistant_log_count = crud.assistant_log.count_by_user_id(db=db, user_id=user_id, status_id_list=status_id_list, show_deleted_sds=show_deleted_sds)
        total_reanalysis_log_count = crud.assistant_log_reanalysis.count_by_user_id(db=db, user_id=user_id, status_id_list=status_id_list, show_deleted_sds=show_deleted_sds)
        total = total_assistant_log_count + total_reanalysis_log_count

        # Calculate offset and limit for each table
        current_offset = page * limit
        reanalysis_log_list = []
        assistant_log_list = []

        if current_offset < total_reanalysis_log_count:
            # Still within reanalysis logs
            reanalysis_log_list = crud.assistant_log_reanalysis.get_by_user_id(
                db=db,
                user_id=user_id,
                offset=current_offset,
                limit=limit,
                status_id_list=status_id_list,
                show_deleted_sds=show_deleted_sds,
            )
            
            # If reanalysis logs don't fill the page, get assistant logs
            reanalysis_fetched = len(reanalysis_log_list)
            if reanalysis_fetched < limit:
                remaining_limit = limit - reanalysis_fetched
                assistant_log_list = crud.assistant_log.get_by_user_id(
                    db=db,
                    user_id=user_id,
                    offset=0,  # Start from beginning of assistant_log
                    limit=remaining_limit,
                    status_id_list=status_id_list,
                    show_deleted_sds=show_deleted_sds,
                )
        else:
            # We've passed all reanalysis logs, only get assistant logs
            assistant_offset = current_offset - total_reanalysis_log_count
            assistant_log_list = crud.assistant_log.get_by_user_id(
                db=db,
                user_id=user_id,
                offset=assistant_offset,
                limit=limit,
                status_id_list=status_id_list,
                show_deleted_sds=show_deleted_sds,
            )

        # Combine in priority order (reanalysis first)
        combined_list = list(reanalysis_log_list) + list(assistant_log_list)

        res = jsonable_encoder({"assistant_logs": combined_list, "total": total})  # noqa E501
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/{user_id}/count", response_model=GetAssistantFilesCount)
async def get_assistant_files_count(
    *,
    db: Session = Depends(deps.get_db),
    user_id: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
    okta_user=Depends(deps.get_okta_user),
) -> Any:
    try:
        is_admin = await deps.is_group_user(
            group_id_list=[*settings.OKTA_GROUP_ID_ADMIN],
            user_id=okta_user.get("uid", "")
        )
        # Assistantユーザーが他のユーザーの情報を閲覧しようとしたらエラーになる
        if is_admin is False and current_user.uuid != user_id:  # noqa E501
            return JSONResponse(
                status_code=403, content={"message": "Not Authenticated"},
            )

        result = crud.assistant_log.count_by_user_id(db=db, user_id=user_id)

        res = jsonable_encoder({"total": result, })
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put(
    "/{assistant_log_id}/end", response_model=UpdateAdminSdsAssistantLogEndResponse,  # noqa E501
)
async def update_admin_sds_assistant_log_end(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
    okta_user=Depends(deps.get_okta_user),
) -> Any:
    try:
        prev_assistant_log = crud.assistant_log.get_by_id(db=db, id=assistant_log_id)  # noqa E501
        if prev_assistant_log is None:
            return JSONResponse(content="Bad Request", status_code=400)
        sds_id = prev_assistant_log.sds_id
        sds = crud.sds.get_sds(db=db, uuid=sds_id, has_product=True)
        if sds is None or sds.status_id is None:
            return JSONResponse(content={"detail": "不正なリクエストです"}, status_code=400)  # noqa E501
        if sds.status_id >= StatusId.SECOND_CHECK_PROCESSING:
            return JSONResponse(
                content={"detail": "ダブルチェック作業が開始されているため、変更できません"}, status_code=400  # noqa E501
            )
        if len(sds.sds_products) == 0:
            return JSONResponse(
                content={"detail": "製品が入力されていません"}, status_code=400  # noqa E501
            )

        prev_assistant_log_list = crud.assistant_log.get_by_sds_id(db=db, sds_id=sds_id)  # noqa E501

        for prev_assistant_log in prev_assistant_log_list:
            obj_in_assistant_log = AssistantLogUpdate(
                id=prev_assistant_log.id,
                started_at=prev_assistant_log.started_at,
                ended_at=datetime.now(),
                deleted_at=None,
            )
            assistant_log = crud.assistant_log.update(
                db=db, id=prev_assistant_log.id, obj_in=obj_in_assistant_log
            )

        crud.sds.update_sds_status_id(
            db=db,
            sds_id=sds_id,
            obj_in=SdsUpdateStatusId(
                status_id=StatusId.FIRST_CHECK_DONE),  # type: ignore
        )

        is_supervisor_and_more = await deps.is_group_user(
            group_id_list=[
                *settings.OKTA_GROUP_ID_SUPERVISOR,
                *settings.OKTA_GROUP_ID_MANAGER,
                *settings.OKTA_GROUP_ID_ADMIN,
            ],
            user_id=okta_user.get("uid", "")
        )

        # 仕分け者レベル以上は、2次チェック完了とする
        if is_supervisor_and_more:
            if sds.revision_group_uuid is None:
                crud.sds.update_revision_group_uuid(db=db, sds_uuid=sds.uuid)

            if sds.company_id:
                crud.sds.apply_revision_copy_fields(db=db, company_id=sds.company_id, target_sds=sds)

            for prev_assistant_log in prev_assistant_log_list:
                crud.sds.update_sds_status_id(
                    db=db,
                    sds_id=sds_id,
                    obj_in=SdsUpdateStatusId(
                        status_id=StatusId.SECOND_CHECK_DONE),  # type: ignore
                )

                obj_in_assistant_cross_check_log = AssistantLogCrossCheckCreate(
                    sds_id=sds_id,
                    user_id=prev_assistant_log.user_id,
                    started_at=datetime.now(),
                    ended_at=datetime.now()
                )  # type: ignore
                crud.assistant_log_cross_check.create(db=db, obj_in=obj_in_assistant_cross_check_log)  # noqa E501

        db.commit()

        res = jsonable_encoder(
            {
                "assistant_log": assistant_log,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        db.rollback()
        cloud_logger.log_exception(e)
        raise HTTPException(
            status_code=400, detail=f"{e}",
        )


@router.delete(
    "/{assinstant_log_id}",
    response_model=schemas.assistant_log.AssistantLogResponse,
)
def delete_assistant_files(
    *,
    db: Session = Depends(deps.get_db),
    assinstant_log_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        assistant_log = crud.assistant_log.delete(db=db, id=assinstant_log_id,)

        db.commit()

        return assistant_log

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.delete(
    "/cross-checks/{cross_check_id}",
    response_model=schemas.assistant_log_cross_check.AssistantLogCrossCheckResponse,
)
def delete_assistant_cross_check(
    *,
    db: Session = Depends(deps.get_db),
    cross_check_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        assistant_log_cross_check = crud.assistant_log_cross_check.delete(
            db=db, 
            id=cross_check_id,
        )

        db.commit()

        return assistant_log_cross_check

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.put(
    "/{assistant_log_id}",
    response_model=schemas.assistant_log.AssistantLogResponse,
)
def update_assistant_log(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_id: int = 0,
    obj_in: schemas.assistant_log.AssistantLogUpdate,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        assistant_log = crud.assistant_log.update(
            db=db,
            id=assistant_log_id,
            obj_in=obj_in,
        )

        db.commit()

        return assistant_log

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.put(
    "/cross-checks/{cross_check_id}",
    response_model=schemas.assistant_log_cross_check.AssistantLogCrossCheckResponse,
)
def update_assistant_cross_check(
    *,
    db: Session = Depends(deps.get_db),
    cross_check_id: int = 0,
    obj_in: schemas.assistant_log_cross_check.AssistantLogCrossCheckUpdate,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        result = crud.assistant_log_cross_check.update(
            db=db,
            id=cross_check_id,
            obj_in=obj_in,
        )
        
        db.commit()
        return result

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        raise HTTPException(
            status_code=400,
            detail=f"Bad Request: {str(e)}",
        )


@router.post(
    "/",
    response_model=schemas.assistant_log.AssistantLogResponse,
)
def create_assistant_log(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_in: schemas.assistant_log.AssistantLogCreate,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        assistant_log = crud.assistant_log.create(
            db=db, 
            obj_in=assistant_log_in
        )

        db.commit()

        return assistant_log

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )


@router.post(
    "/cross-checks/",
    response_model=schemas.assistant_log_cross_check.AssistantLogCrossCheckResponse,
)
def create_assistant_log_cross_check(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_cross_check_in: schemas.assistant_log_cross_check.AssistantLogCrossCheckCreate,
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        assistant_log_cross_check = crud.assistant_log_cross_check.create(
            db=db, 
            obj_in=assistant_log_cross_check_in
        )

        db.commit()

        return assistant_log_cross_check

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        raise HTTPException(
            status_code=400, detail="Bad Request",
        )
