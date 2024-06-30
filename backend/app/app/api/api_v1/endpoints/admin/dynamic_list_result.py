import os
from datetime import timedelta
from typing import Any, List

from app import crud
from app.api import deps
from app.constant.enum import SourceTypeId, StatusId
from app.core.config import settings
from app.core.security import generate_jwt_token
from app.plugin.cloud_logger import CloudLogger
from app.schemas.dynamic_list import DynamicListUpdate
from app.schemas.dynamic_list_result import (DynamicListResultCreate,
                                             DynamicListResultRequest,
                                             DynamicListResultUpdate)
from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()

# Temporary Redirectになるので、下記ハイフンは消さないこと
@router.post("/{company_id}/{dynamic_list_id}/")
def create_dynamic_list_result(
    *,
    company_id: str,
    dynamic_list_id: int,
    results: List[DynamicListResultRequest],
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
            return JSONResponse(content={"detail": "トークン不一致です"}, status_code=401)

        current_sds_ids = list({r.uuid for r in results})

        # 「現在の結果に存在しない前回の結果、かつsource="batch"のもの」についてdeleted_atを設定
        crud.dynamic_list_result.batch_delete_unneeded_results(db, dynamic_list_id=dynamic_list_id, current_sds_ids=current_sds_ids)

        for result in results:
            db_obj = crud.dynamic_list_result.get_by_dynamic_list_id_and_sds_id(
                db, dynamic_list_id=dynamic_list_id, sds_id=result.uuid, show_deleted_at=True)

            if db_obj:
                if result.cause != db_obj.cause or db_obj.deleted_at is not None:
                    obj_in = DynamicListResultUpdate(
                        id=db_obj.id,
                        dynamic_list_id=db_obj.dynamic_list_id,
                        sds_id=db_obj.sds_id,
                        company_id=db_obj.company_id,
                        source=db_obj.source,
                        cause=result.cause,
                        deleted_at=None,
                    )
                    crud.dynamic_list_result.update(
                        db, obj_in=obj_in, db_obj=db_obj
                    )
            else:
                new_obj = DynamicListResultCreate(
                    dynamic_list_id=dynamic_list_id,
                    sds_id=result.uuid,
                    company_id=result.company_id,
                    source=SourceTypeId.BATCH.value,
                )
                if result.cause:
                    new_obj.cause = result.cause
                crud.dynamic_list_result.create(db, obj_in=new_obj)

        last_count = crud.sds.count_sdses(db, company_id=company_id, status_id_list=[
                                          StatusId.SECOND_CHECK_DONE, StatusId.PROCESSED, StatusId.COMPLETED])
        dynamic_list_db_obj = crud.dynamic_list.get_by_id(
            db=db, id=dynamic_list_id)

        if dynamic_list_db_obj is not None:
            dynamic_list_obj_in = DynamicListUpdate(
                id=dynamic_list_db_obj.id,
                name=dynamic_list_db_obj.name,
                query=dynamic_list_db_obj.query,
                company_id=dynamic_list_db_obj.company_id,
                last_count=last_count,
                created_by=dynamic_list_db_obj.created_by,
            )
            crud.dynamic_list.update(
                db=db, obj_in=dynamic_list_obj_in, db_obj=dynamic_list_db_obj)

        db.commit()
        return JSONResponse(status_code=200, content="OK",)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
