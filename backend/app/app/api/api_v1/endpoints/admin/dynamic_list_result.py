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
        
        result = db.execute(text(obj_in.query))
        result_list = [dict(row) for row in result]

        # CRUD関数を使ってresult_listをupsert
        upserted_result_list = crud.dynamic_list_result.upsert_dynamic_list_result(db=db, obj_in=result_list)
        
        print(upserted_result_list)
        return upserted_result_list
    

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
