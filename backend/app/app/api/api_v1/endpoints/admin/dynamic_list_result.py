import os
from datetime import datetime
from typing import Any, Dict, List, Optional

from app import crud
from app.api import deps
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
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


@router.post("/", response_model=None)
def create_dynamic_list_result(
    *,
    obj_in: DynamicListResultQuery,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        query_string = obj_in.query.strip().lower()

        if not query_string.startswith("select"):
            raise ValueError("SELECT文以外は実行できません。")
        
        results = list(db.execute(text(obj_in.query)))

        # 全ての前回の結果を取得
        previous_results = crud.dynamic_list_result.get_all_by_dynamic_list_id(db, dynamic_list_id=obj_in.dynamic_list_id)
        current_sds_ids = [r.uuid for r in results]

        # 現在の結果に存在しない前回の結果についてdeleted_atを設定
        for previous_result in previous_results:
            if previous_result.sds_id not in current_sds_ids:
                crud.dynamic_list_result.delete(db=db, id=previous_result.id)

        for result in results:
            db_obj = crud.dynamic_list_result.get_by_dynamic_list_id_and_sds_id(db, dynamic_list_id = obj_in.dynamic_list_id, sds_id = result.uuid)

            if db_obj:
                crud.dynamic_list_result.update(db=db, id=db_obj.id)
            else:
                new_obj = DynamicListResultCreate(
                    dynamic_list_id=obj_in.dynamic_list_id,
                    sds_id=result.uuid,
                    company_id=result.company_id,
                )
                crud.dynamic_list_result.create(db, obj_in=new_obj)

        db.commit()
        return JSONResponse(status_code=200, content="OK",)
    

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
