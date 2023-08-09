import os
from datetime import datetime
from typing import Any, Optional

from app import crud
from app.api import deps
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.dynamic_list import (DynamicListCreate, DynamicListInDBBase,
                                      DynamicListUpdate)
from fastapi import APIRouter, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt
from pydantic import BaseModel
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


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