from datetime import datetime
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.enum import StatusId
from app.core.config import settings
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.assistant_log_reanalysis import AssistantLogReanalysisUpdate
from app.schemas.sds import SdsUpdateStatusId

router = APIRouter()
cloud_logger = CloudLogger()


class UpdateAdminSdsAssistantLogReanalysisEndResponse(schemas.base.BaseSchema):
    assistant_log_reanalysis: schemas.assistant_log_reanalysis.AssistantLogReanalysisResponse


@router.put(
    "/{assistant_log_reanalysis_id}/end",
    response_model=UpdateAdminSdsAssistantLogReanalysisEndResponse,
)
async def update_admin_sds_assistant_log_reanalysis_end(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_reanalysis_id: int = 0,
    current_user: User = Depends(deps.is_assistant_and_more),
    okta_user=Depends(deps.get_okta_user),
) -> Any:
    try:
        # Get the reanalysis log by id
        prev_log = crud.assistant_log_reanalysis.get_by_id(
            db=db, id=assistant_log_reanalysis_id
        )
        
        if prev_log is None:
            return JSONResponse(content="Bad Request", status_code=400)
        
        sds_id = prev_log.sds_id
        sds = crud.sds.get_sds(db=db, uuid=sds_id, has_product=True)
        
        if sds is None or sds.status_id is None:
            return JSONResponse(
                content={"detail": "不正なリクエストです"}, status_code=400
            )
        
        if sds.status_id != StatusId.REANALYSIS_PROCESSING:
            return JSONResponse(
                content={"detail": "再分析中のステータスではありません"}, status_code=400
            )
        
        if len(sds.sds_products) == 0:
            return JSONResponse(
                content={"detail": "製品が入力されていません"}, status_code=400
            )

        # Update ended_at for the reanalysis log
        obj_in_assistant_log_reanalysis = AssistantLogReanalysisUpdate(
            id=prev_log.id,
            started_at=prev_log.started_at,
            ended_at=datetime.now(),
            deleted_at=None,
        )
        assistant_log_reanalysis = crud.assistant_log_reanalysis.update(
            db=db, id=prev_log.id, obj_in=obj_in_assistant_log_reanalysis
        )

        # Update SDS status to SECOND_CHECK_DONE (reanalysis complete)
        crud.sds.update_sds_status_id(
            db=db,
            sds_id=sds_id,
            obj_in=SdsUpdateStatusId(status_id=StatusId.SECOND_CHECK_DONE),
        )

        is_supervisor_and_more = await deps.is_group_user(
            group_id_list=[
                *settings.OKTA_GROUP_ID_SUPERVISOR,
                *settings.OKTA_GROUP_ID_MANAGER,
                *settings.OKTA_GROUP_ID_ADMIN,
            ],
            user_id=okta_user.get("uid", ""),
        )

        # For supervisor and above, update revision group
        if is_supervisor_and_more:
            if sds.revision_group_uuid is None:
                crud.sds.update_revision_group_uuid(db=db, sds_uuid=sds.uuid)

            if sds.company_id:
                crud.sds.apply_revision_copy_fields(
                    db=db, company_id=sds.company_id, target_sds=sds
                )

        db.commit()

        res = jsonable_encoder(
            {
                "assistant_log_reanalysis": assistant_log_reanalysis,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        db.rollback()
        cloud_logger.log_exception(e)
        raise HTTPException(
            status_code=400,
            detail=f"{e}",
        )


@router.get("/{sds_id}")
def get_assistant_logs_reanalysis(
    *,
    sds_id: str,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_assistant_and_more),
):
    try:
        assistant_log_reanalysis_list = crud.assistant_log_reanalysis.find_by_sds_id(
            db=db, sds_id=sds_id
        )
        return assistant_log_reanalysis_list

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request")

