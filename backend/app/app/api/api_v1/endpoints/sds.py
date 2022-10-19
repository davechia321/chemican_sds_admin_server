import json
from typing import Any

from fastapi import APIRouter, Form, Depends, HTTPException, Path
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import schemas
from app.api import deps
from app.crud import crud_sds

router = APIRouter()


@router.put("/{sds_uuid}/data", response_model=schemas.Sds)
def update_sds_data(
    *,
    db: Session = Depends(deps.get_db),
    sds_uuid: str = Path(...),
    result: str = Form(default=""),
) -> Any:
    """
    Args: sds_uuid(str): sdsテーブルのuuid。
    Form: result(str): スキャンした結果。cloud functions上でjson.dumpsしたstrオブジェクトが格納されている

    Returns: None
    """
    try:
        data = json.loads(result)
        sds = crud_sds.sds.get_sds(db=db, uuid=sds_uuid)
        if sds is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        obj_in = schemas.sds.SdsUpdate(
            uuid=sds.uuid,
            company_id=sds.company_id,
            file_id=sds.file_id,
            data=json.dumps(data),
        )
        crud_sds.sds.update(db=db, db_obj=sds, obj_in=obj_in)

        return JSONResponse(content=obj_in)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
