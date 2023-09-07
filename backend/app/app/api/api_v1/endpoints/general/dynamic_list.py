import os
from datetime import datetime
from typing import Any, Optional

from app import crud
from app.api import deps
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.dynamic_list import (DynamicListInDBBase4User,
                                      DynamicListsWithTotal4User)
from fastapi import APIRouter, Depends, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt
from pydantic import BaseModel
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()

@router.get("", response_model=DynamicListsWithTotal4User)
def read_dynamic_lists(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = 50,
    page: Optional[int] = 0,
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
) -> Any:
    try:
        skip = page * limit

        dynamic_lists = crud.dynamic_list.get_multi_by_company_id(
            db=db, company_id=current_user.company_id, limit=limit, skip=skip
        )
        for dl in dynamic_lists:
            dl.total = crud.dynamic_list_result.get_dynamic_list_result_count_by_list_id(db=db, dynamic_list_id=dl.id, company_id=current_user.company_id)
            dl.updated_at = crud.dynamic_list_result.get_latest_update_by_list_id(db=db, dynamic_list_id=dl.id, company_id=current_user.company_id) or None

        total = crud.dynamic_list.count(db=db, company_id=current_user.company_id)
        dynamic_lists = sorted(dynamic_lists, key=lambda x: x.updated_at or datetime.min, reverse=True)

        return DynamicListsWithTotal4User(total=total, items=dynamic_lists)

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/{dynamic_list_id}", response_model=DynamicListInDBBase4User)
def read_dynamic_list(
    *,
    db: Session = Depends(deps.get_db),
    dynamic_list_id: int,
    current_user: User = Depends(deps.is_whitelist_ip_return_user)
) -> Any:
    try:
        dynamic_list = crud.dynamic_list.get_by_id(db=db, id=dynamic_list_id)
        if current_user.company_id != dynamic_list.company_id:
            raise ValueError("指定されたIDのDynamicListの閲覧権限がありません。")

        if not dynamic_list:
            raise ValueError("指定されたIDのDynamicListは存在しません。")
        dynamic_list.total = crud.dynamic_list_result.get_dynamic_list_result_count_by_list_id(db=db, dynamic_list_id=dynamic_list.id, company_id=current_user.company_id)
        dynamic_list.updated_at = crud.dynamic_list_result.get_latest_update_by_list_id(db=db, dynamic_list_id=dynamic_list.id, company_id=current_user.company_id) or None
        
        return dynamic_list

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)