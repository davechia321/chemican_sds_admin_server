import json
import os
import csv
import io
import urllib.parse
from typing import Any, Optional, List

from app import crud, schemas
from app.api import deps
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.dynamic_list import (
    DynamicListCreate,
    DynamicListsWithTotal,
    DynamicListUpdate,
    DynamicListResponse,
    DynamicListInDBBase,
)
from fastapi import APIRouter, Depends, Query
from fastapi.responses import JSONResponse, StreamingResponse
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
    keyword: Optional[List[str]] = Query(None),
    dynamic_list_id: Optional[int] = None,
    law_id: Optional[int] = None,
    regulation_id: Optional[int] = None,
    sort_field: Optional[str] = Query(None),
    sort_order: Optional[str] = Query("asc"),
    current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        skip = page * limit

        dynamic_lists = crud.dynamic_list.get_multi(
            db=db,
            company_id=company_id,
            keywords=keyword,
            dynamic_list_id=dynamic_list_id,
            law_id=law_id,
            regulation_id=regulation_id,
            sort_field=sort_field,
            sort_order=sort_order,
            limit=limit,
            skip=skip
        )
        total = crud.dynamic_list.count(
            db=db,
            company_id=company_id,
            keywords=keyword,
            dynamic_list_id=dynamic_list_id,
            law_id=law_id,
            regulation_id=regulation_id
        )

        return JSONResponse(
            content=jsonable_encoder({
                "total": total,
                "items": dynamic_lists,
            })
        )

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.get("/{dynamic_list_id}", response_model=DynamicListInDBBase)
def read_dynamic_list_by_id(
    *,
    dynamic_list_id: int,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_admin),
) -> Any:
    try:
        dynamic_list = crud.dynamic_list.get_by_id(db=db, id=dynamic_list_id)

        if dynamic_list is None:
            return JSONResponse(
                content={"detail": "指定されたIDの動的リストが見つかりません"},
                status_code=404
            )

        return JSONResponse(
            content=jsonable_encoder(dynamic_list)
        )

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request")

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


@router.get("/{dynamic_list_id}/export-csv")
def export_dynamic_list_csv(
    *,
    dynamic_list_id: int,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_manager_and_more),
) -> StreamingResponse:
    """
    Export dynamic list results as CSV file for download.
    
    This endpoint fetches dynamic list results from the database
    and returns them as a properly formatted CSV file.
    """
    try:
        # Get dynamic list to verify it exists and get company_id
        dynamic_list = crud.dynamic_list.get_by_id(db=db, id=dynamic_list_id)
        if dynamic_list is None:
            return JSONResponse(content={"detail": "Dynamic list not found"}, status_code=404)
        
        # Get results from dynamic_list_result table
        results = crud.dynamic_list_result.get_multi_by_dynamic_list_id_and_company_id(
            db=db,
            dynamic_list_id=dynamic_list_id,
            company_id=dynamic_list.company_id
        )
        
        # Create CSV content
        output = io.StringIO()
        fieldnames = [
            "ID", "Company ID", "User ID", "SDS ID", "Dynamic List ID",
            "Source", "Cause", "Note", "Created At", "Updated At", "Deleted At"
        ]
        
        writer = csv.DictWriter(output, fieldnames=fieldnames)
        writer.writeheader()
        
        for result in results:
            csv_row = {
                "ID": result.id,
                "Company ID": result.company_id,
                "User ID": result.user_id or "",
                "SDS ID": result.sds_id,
                "Dynamic List ID": result.dynamic_list_id,
                "Source": result.source,
                "Cause": result.cause or "",
                "Note": result.note or "",
                "Created At": result.created_at.isoformat() if result.created_at else "",
                "Updated At": result.updated_at.isoformat() if result.updated_at else "",
                "Deleted At": result.deleted_at.isoformat() if result.deleted_at else ""
            }
            writer.writerow(csv_row)
        
        # Prepare CSV for streaming
        output.seek(0)
        csv_content = output.getvalue()
        output.close()
        
        # Create filename with dynamic list name
        filename = f"{dynamic_list.name}_2025-09-05.csv"
        encoded_filename = urllib.parse.quote(filename, safe='')
        
        # Return as streaming response with proper headers
        return StreamingResponse(
            io.BytesIO(csv_content.encode('utf-8-sig')),
            media_type='text/csv',
            headers={
                'Content-Disposition': f'attachment; filename*=UTF-8\'\'{encoded_filename}'
            }
        )
        
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=500, content={"detail": "Failed to export CSV"})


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
