import os
from datetime import datetime
from typing import Any, Optional

from app import crud
from app.api import deps
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.dynamic_list import (DynamicListCreate, DynamicListInDBBase,
                                      DynamicListsWithTotal, DynamicListUpdate)
from fastapi import APIRouter, Depends, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt
from pydantic import BaseModel
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()

@router.get("/", response_model=DynamicListsWithTotal)
def read_dynamic_lists(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = 50,
    page: Optional[int] = 1,
    company_id: Optional[str] = None,
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        skip = page * limit

        if company_id is None:
            dynamic_lists = crud.dynamic_list.get_multi(db=db, limit=limit, skip=skip)
        else:
            dynamic_lists = crud.dynamic_list.get_multi_by_company_id(
                db=db, company_id=company_id, limit=limit, skip=skip
            )
        total = len(dynamic_lists)

        return DynamicListsWithTotal(total=total, items=dynamic_lists)

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/", response_model=DynamicListInDBBase)
def create_dynamic_list(
    *,
    obj_in: DynamicListCreate,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        dynamic_list = crud.dynamic_list.create(db=db, obj_in=obj_in)
        db.commit()

        return dynamic_list

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put("/{dynamic_list_id}", response_model=DynamicListInDBBase)
def update_sds_type(
    *,
    dynamic_list_id: int,
    obj_in: DynamicListUpdate,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        db_obj = crud.dynamic_list.get_by_id(db=db, id=dynamic_list_id)
        if db_obj is None:
            return JSONResponse(content={"data": "対象のレコードが存在しません"}, status_code=400)
        
        dynamic_list = crud.dynamic_list.update(db=db, obj_in=obj_in, db_obj=db_obj)
        db.commit()

        return dynamic_list

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
    

@router.delete("/{dynamic_list_id}", response_model=DynamicListInDBBase)
def delete_dynamic_list(
    *,
    dynamic_list_id: int,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        db_obj = crud.dynamic_list.get_by_id(db=db, id=dynamic_list_id)
        if db_obj is None:
            return JSONResponse(content={"data": "対象のレコードが存在しません"}, status_code=400)
        
        dynamic_list = crud.dynamic_list.delete(db=db, id=dynamic_list_id)
        db.commit()

        return dynamic_list

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)