import os
from datetime import datetime
from typing import Any, Dict, List, Optional

from app import crud
from app.api import deps
from app.constant.enum import StatusId
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.dynamic_list import DynamicListUpdate
from app.schemas.dynamic_list_result import (DynamicListResultCreate,
                                             DynamicListResultInDBBase,
                                             DynamicListResultQuery,
                                             DynamicListResultUpdate)
from fastapi import APIRouter, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()

# Temporary Redirectになるので、下記ハイフンは消さないこと
@router.post("/", response_model=None)
def create_dynamic_list_result(
    *,
    obj_in: DynamicListResultQuery,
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

        query_string = obj_in.query.strip().lower()

        if not query_string.startswith("select"):
            raise ValueError("SELECT文以外は実行できません。")

        results = list(db.execute(text(obj_in.query)))

        # 全ての前回の結果を取得
        previous_results = crud.dynamic_list_result.get_all_by_dynamic_list_id(db, dynamic_list_id=obj_in.dynamic_list_id)
        current_sds_ids = [r.uuid for r in results]

        # 「現在の結果に存在しない前回の結果、かつsource="batch"のもの」についてdeleted_atを設定
        for previous_result in previous_results:
            if previous_result.sds_id not in current_sds_ids and previous_result.source == "batch":
                crud.dynamic_list_result.delete(db=db, id=previous_result.id)

        for result in results:
            # ユーザーがすでに削除登録したものを復活させない
            db_obj = crud.dynamic_list_result.get_by_dynamic_list_id_and_sds_id(db, dynamic_list_id = obj_in.dynamic_list_id, sds_id = result.uuid, show_deleted_at=True, source="user")

            if db_obj:
                pass
            else:
                new_obj = DynamicListResultCreate(
                    dynamic_list_id=obj_in.dynamic_list_id,
                    sds_id=result.uuid,
                    company_id=result.company_id,
                    source="batch",
                )
                result_dict = dict(result)
                if result_dict.get("cause"):
                    new_obj.cause = result.cause
                crud.dynamic_list_result.create(db, obj_in=new_obj)

        last_count = crud.sds.count_sdses(db, company_id=obj_in.company_id, status_id_list=[StatusId.SECOND_CHECK_DONE, StatusId.PROCESSED, StatusId.COMPLETED])
        dynamic_list_db_obj = crud.dynamic_list.get_by_id(db=db, id=obj_in.dynamic_list_id)
        dynamic_list_obj_in = DynamicListUpdate(
            id=dynamic_list_db_obj.id,
            name=dynamic_list_db_obj.name,
            query=dynamic_list_db_obj.query,
            company_id=dynamic_list_db_obj.company_id,
            last_count=last_count,
            created_by=dynamic_list_db_obj.created_by,
        )
        crud.dynamic_list.update(db=db, obj_in=dynamic_list_obj_in, db_obj=dynamic_list_db_obj)

        db.commit()
        return JSONResponse(status_code=200, content="OK",)
    

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
