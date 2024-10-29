from typing import Any, Optional
import pprint
from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app import crud
from app.api import deps
from app.models.user import User
from app.plugin.google_drive import (
    MIME_TYPE_FOLDER,
    GoogleDrive,
)
from app.plugin.cloud_logger import CloudLogger
from app.schemas.base import BaseSchema
from returns.pipeline import is_successful

router = APIRouter()
cloud_logger = CloudLogger()
google_drive = GoogleDrive()


class GetBulkUploadDriveFolderResponse(BaseSchema):
    folder_name: str
    message: Optional[str]


@router.get(
    "/bulk_upload_drive_folders/{folder_id}",
    response_model=GetBulkUploadDriveFolderResponse,
)
def get_bulk_upload_drive_folder(
    *,
    db: Session = Depends(deps.get_db),
    folder_id: str,
    _current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        result = google_drive.get_file(folder_id)
        if not is_successful(result):
            return JSONResponse(content={"message": result.failure()}, status_code=500)
        drive_folder = result.unwrap()
        if drive_folder.mime_type != MIME_TYPE_FOLDER:
            return JSONResponse(
                content={"message": "フォルダのIDを指定してください"}, status_code=500
            )
        # TODO: 登録済みかどうかをチェック
        # return JSONResponse(
        #     content={"folder_name": drive_folder.name, "message": "すでに登録済みです"}, status_code=200
        # )
        return JSONResponse(content={"folder_name": drive_folder.name}, status_code=200)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


class BulkUploadSdsRequest(BaseSchema):
    folder_id: str
    company_id: str
    upload_user_id: str
    department_id: Optional[str]


# 一括SDSアップロードの受付を行う
@router.post("/bulk_upload_sds")
def bulk_upload_sds(
    *,
    db: Session = Depends(deps.get_db),
    request_param: BulkUploadSdsRequest,
    _current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        pprint.pp(request_param)
        # 入力値チェック
        if not request_param.folder_id:
            return JSONResponse(
                content={"message": "フォルダIDが設定されていません"}, status_code=500
            )
        if not request_param.company_id:
            return JSONResponse(
                content={"message": "企業IDが設定されていません"}, status_code=500
            )
        if not request_param.upload_user_id:
            return JSONResponse(
                content={"message": "アップロードユーザーIDが設定されていません"},
                status_code=500,
            )

        result = google_drive.get_file(request_param.folder_id)
        if not is_successful(result):
            return JSONResponse(content={"message": result.failure()}, status_code=500)
        drive_folder = result.unwrap()
        if drive_folder.mime_type != MIME_TYPE_FOLDER:
            return JSONResponse(
                content={"message": "正しいフォルダIDを指定してください"},
                status_code=500,
            )

        # 企業IDとユーザーID、部署IDの存在チェック
        company = crud.company.get_by_uuid(
            db=db,
            uuid=request_param.company_id,
        )
        if company is None:
            return JSONResponse(
                content={"message": "無効な企業IDです"},
                status_code=500,
            )
        upload_user = crud.user.get_by_uuid_and_company_id(
            db=db,
            uuid=request_param.upload_user_id,
            company_id=request_param.company_id,
        )
        if upload_user is None:
            return JSONResponse(
                content={"message": "無効なアップロードユーザーIDです"},
                status_code=500,
            )
        if (
            request_param.department_id is not None
            and len(request_param.department_id) > 0
        ):
            pprint.pp("department kitayooooooo")
            department = crud.department.get_by_uuid(
                db=db,
                department_id=request_param.department_id,
                company_id=request_param.company_id,
            )
            if department is None:
                return JSONResponse(
                    content={"message": "無効な部署IDです"},
                    status_code=500,
                )

        # TODO: フォルダに含まれるファイル一覧を取得し、DBに登録する
        result2 = google_drive.get_files(request_param.folder_id)
        if not is_successful(result2):
            return JSONResponse(content={"message": result2.failure()}, status_code=500)
        drive_files= result2.unwrap()
        pprint.pp(drive_files)

        return JSONResponse(content={"data": "登録完了"}, status_code=200)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
