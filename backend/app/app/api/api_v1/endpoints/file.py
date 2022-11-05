import base64
import datetime
import json
import uuid
from typing import Any

import requests
from fastapi import APIRouter, Depends, File, Form, HTTPException, Path, UploadFile
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.enum import StatusId
from app.constant.constant import MAX_FILE_SIZE
from app.core.config import settings
from app.crud import crud_file

router = APIRouter()


@router.put("/{file_uuid}/cloud-functions", response_model=schemas.Sds)
def update_from_cloud_function(
    *,
    db: Session = Depends(deps.get_db),
    file_uuid: str = Path(...),
    result: str = Form(default=""),
    whole_text: str = Form(default=""),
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
            user_id=file.user_id,
            published_at=file.published_at,
            status_id=StatusId.PROCESSED,
            country=None,
            note=file.note,
            sds=schemas.sds.SdsUpdate(
                uuid=file.sds.uuid,
                company_id=file.sds.company_id,
                file_id=file.sds.file_id,
                data=json.dumps(data),
                deleted_at=file.sds.deleted_at,
                whole_text=whole_text,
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


@router.post("/demo", response_model=schemas.Company)
async def post_sds_for_demonstration(
    *,
    db: Session = Depends(deps.get_db),
    file: UploadFile = File(...),
) -> Any:
    """
    Args: company_id(str): companyテーブルのuuid。
    Form: sds(UploadFile): スキャンするファイルのデータ

    Returns: None

    Note:
        Cloud Storageに読み取るSDSをアップロードする(demo用フォルダに保存)
    """
    try:
        filename = file.filename
        pdf_bytes = file.file.read()
        if len(pdf_bytes) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        # アップロードするデータを初期化
        file_uuid: str = str(uuid.uuid4())
        sds_uuid: str = str(uuid.uuid4())
        timestamp: int = int(datetime.datetime.now().timestamp())
        upload_filename = f"{timestamp}.{filename}"  # 例: 1665318031.filename.pdf
        file_path = f"{settings.ENV}/{upload_filename}"  # demo用のフォルダに保存する

        # ファイルをstorageにアップロード
        crud.crud_storage.upload(
            bucket="sds-scan-demo",
            filebytes=pdf_bytes,
            path=file_path,
            metadata={
                "file_uuid": file_uuid,
                "sds_uuid": sds_uuid,
                "filename": filename,
                "upload_filename": upload_filename,
                "timestamp": timestamp,
            },
            content_type=file.content_type,
        )

        url = settings.SDS_SCAN_API
        response = requests.post(
            url,
            headers={},
            json={"data": base64.b64encode(pdf_bytes).decode("ascii")},
        )

        if response.status_code != 200:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        return JSONResponse(
            content=jsonable_encoder(
                {
                    "data": response.json(),
                }
            )
        )

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
