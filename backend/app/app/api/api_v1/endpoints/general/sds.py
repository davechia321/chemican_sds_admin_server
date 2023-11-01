import base64
import datetime
import uuid
from typing import Any

import requests
from app import crud
from app.api import deps
from app.constant.constant import MAX_FILE_SIZE
from app.constant.enum import StatusId
from app.core.config import settings
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.sds import SdsReanalysis, SdsUpdateStatusId
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()




@router.post("/{sds_id}/reanalysis", response_model=str)
def reanalysis(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    sds_reanalysis_obj_in: SdsReanalysis,
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        sds = crud.sds.get_sds(db=db, uuid=sds_id, has_assistant_log=True, has_assistant_log_cross_check=True)
        
        if sds is None or sds.status_id is None:
            return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)

        if sds.company_id != current_user.company_id:
            return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)

        if sds.status_id != StatusId.SECOND_CHECK_DONE and sds.status_id != StatusId.PROCESSED and sds.status_id != StatusId.COMPLETED and sds.status_id != StatusId.ERROR:
            return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)

        for log in sds.assistant_logs:
            crud.assistant_log.delete(db=db, id=log.id)

        for cross_check_log in sds.assistant_log_cross_checks:
            crud.assistant_log_cross_check.delete(db=db, id=cross_check_log.id)

        for cannot_analysis_log in sds.assistant_log_cannot_analysis:
            crud.assistant_log_cannot_analysis.delete(db=db, id=cannot_analysis_log.id)

        crud.sds.update_sds_status_id(
            db=db,
            sds_id=sds.uuid, # type: ignore
            obj_in=SdsUpdateStatusId(status_id=StatusId.ASSORT), # type: ignore
        )

        crud.user_reanalysis_comment.create(
            db=db,
            obj_in={
                "user_id": current_user.uuid,
                "sds_id": sds.uuid,
                "comment": sds_reanalysis_obj_in.comment,
            }, # type: ignore
        )

        db.commit()

        res = "reanalysis done"
        return res

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)