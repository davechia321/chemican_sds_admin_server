import base64
import datetime
import uuid
from typing import Any

import requests
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.constant import MAX_FILE_SIZE
from app.core.config import settings
from app.plugin.cloud_logger import CloudLogger

router = APIRouter()
cloud_logger = CloudLogger()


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
            return JSONResponse(
                status_code=400,
                content="Bad Request",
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
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )

        return JSONResponse(
            content=jsonable_encoder(
                {
                    "data": response.json(),
                }
            )
        )

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
