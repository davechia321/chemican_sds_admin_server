import json
from typing import Any

from fastapi import APIRouter, Form, Depends, HTTPException, Path
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import schemas
from app.api import deps
from app.crud import crud_file
from app.constant.enum import StatusId

router = APIRouter()


@router.put("/{file_uuid}/cloud-functions", response_model=schemas.Sds)
def update_from_cloud_function(
    *,
    db: Session = Depends(deps.get_db),
    file_uuid: str = Path(...),
    result: str = Form(default=""),
) -> Any:
    """
    Args: sds_uuid(str): sdsテーブルのuuid。
    Form: result(str): スキャンした結果。cloud functions上でjson.dumpsしたstrオブジェクトが格納されている

    Returns: None
    """
    try:
        data = json.loads(result)
        file = crud_file.file.get_file(db=db, uuid=file_uuid)
        if file is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        obj_in = schemas.file.FileUpdate(
            uuid=file_uuid,
            name=file.name,
            timestamp=file.timestamp,
            company_id=file.company_id,
            published_at=file.published_at,
            status_id=StatusId.PROCESSED,
            sds=schemas.sds.SdsUpdate(
                uuid=file.sds.uuid,
                company_id=file.sds.company_id,
                file_id=file.sds.file_id,
                data=json.dumps(data),
                deleted_at=file.sds.deleted_at,
            ),
        )
        crud_file.file.update(db=db, db_obj=file, obj_in=obj_in)

        return JSONResponse(content={})

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
