import json
import os
from typing import Any, Optional

from app import crud, schemas
from app.api import deps
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.dynamic_list import (
    DynamicListCreate,
    DynamicListsWithTotal,
    DynamicListUpdate,
    DynamicListResponse,
)
from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from google.cloud import tasks_v2
from jose import jwt
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


class ReadDynamicLists(schemas.base.BaseModel):
    total: int
    items: DynamicListResponse


@router.get("", response_model=DynamicListsWithTotal)
def read_dynamic_lists(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = 50,
    page: Optional[int] = 0,
    company_id: Optional[str] = None,
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        skip = page * limit

        if company_id is None:
            dynamic_lists = crud.dynamic_list.get_multi(
                db=db, limit=limit, skip=skip)
            total = crud.dynamic_list.count(db=db)
        else:
            dynamic_lists = crud.dynamic_list.get_multi_by_company_id(
                db=db, company_id=company_id, limit=limit, skip=skip
            )
            total = crud.dynamic_list.count(db=db, company_id=company_id)

        return JSONResponse(
            content=jsonable_encoder({
                "total": total,
                "items": dynamic_lists,
            })
        )

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("", response_model=DynamicListResponse)
def create_dynamic_list(
    *,
    obj_in: DynamicListCreate,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        dynamic_list = crud.dynamic_list.create(db=db, obj_in=obj_in)

        db.commit()
        db.refresh(dynamic_list)

        return JSONResponse(
            content=jsonable_encoder(dynamic_list)
        )

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put("/{dynamic_list_id}", response_model=DynamicListResponse)
def update_dynamic_list(
    *,
    dynamic_list_id: int,
    obj_in: DynamicListUpdate,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        db_obj = crud.dynamic_list.get_by_id(db=db, id=dynamic_list_id)
        if db_obj is None:
            return JSONResponse(content={"detail": "対象のレコードが存在しません"}, status_code=400)

        dynamic_list = crud.dynamic_list.update(
            db=db, obj_in=obj_in, db_obj=db_obj)
        db.commit()
        db.refresh(dynamic_list)

        return JSONResponse(
            content=jsonable_encoder(dynamic_list)
        )

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete("/{dynamic_list_id}")
def delete_dynamic_list(
    *,
    dynamic_list_id: int,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        db_obj = crud.dynamic_list.get_by_id(db=db, id=dynamic_list_id)
        if db_obj is None:
            return JSONResponse(content={"detail": "対象のレコードが存在しません"}, status_code=400)

        crud.dynamic_list.delete(db=db, id=dynamic_list_id)
        db.commit()

        return JSONResponse(
            content=jsonable_encoder({})
        )

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("/task_queue")
def get_task_queue(
    *,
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

        dynamic_lists = crud.dynamic_list.get_multi(db=db)

        client = tasks_v2.CloudTasksClient()
        queue_name = client.queue_path(
            'sds-scan', 'us-central1', os.environ.get('CLOUD_TASKS_DYNAMIC_LIST_QUEUE'))

        for dynamic_list in dynamic_lists:
            url = f"{os.environ.get('BACKEND_API_URL')}/api/v1/admin/dynamic_list_results/"
            post_payload = {
                "dynamic_list_id": dynamic_list.id,
                "company_id": dynamic_list.company_id,
                "query": dynamic_list.query,
            }

            task = {
                'http_request': {
                    'http_method': 'POST',
                    'url': url,
                    'headers': {
                        'Authorization': f"Bearer {access_token}",
                        'Content-Type': 'application/json'
                    },
                    'body': json.dumps(post_payload).encode('utf-8')
                }
            }
            # Cloud Tasks API call
            response = client.create_task(
                request={"parent": queue_name, "task": task})

        return JSONResponse(status_code=200, content="OK",)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
