from datetime import datetime
from typing import Any, List, Optional
import pprint
from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app import crud
from app.api import deps
from app.models.bulk_upload_queue import BulkUploadQueue
from app.models.user import User
from app.plugin.google_drive import (
    MIME_TYPE_FOLDER,
    GoogleDrive,
)
from app.plugin.cloud_logger import CloudLogger
from app.schemas.base import BaseSchema
from app.schemas.bulk_upload_job import BulkUploadJobCreate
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
        if drive_folder["mime_type"] != MIME_TYPE_FOLDER:
            return JSONResponse(
                content={"message": "フォルダのIDを指定してください"}, status_code=500
            )
        # TODO: 登録済みかどうかをチェック
        # return JSONResponse(
        #     content={"folder_name": drive_folder.name, "message": "すでに登録済みです"}, status_code=200
        # )
        return JSONResponse(
            content={"folder_name": drive_folder["name"]}, status_code=200
        )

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
    current_user: User = Depends(deps.is_manager_and_more),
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
        if drive_folder["mime_type"] != MIME_TYPE_FOLDER:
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

        # フォルダに含まれるファイル一覧を取得し、DBに登録する
        result2 = google_drive.get_files(request_param.folder_id)
        if not is_successful(result2):
            return JSONResponse(content={"message": result2.failure()}, status_code=500)
        drive_files = result2.unwrap()
        pprint.pp(drive_files)

        try:
            job = crud.bulk_upload_job.create(
                db=db,
                obj_in=BulkUploadJobCreate(
                    execute_user_id=current_user.uuid,
                    company_id=request_param.company_id,
                    upload_user_id=request_param.upload_user_id,
                    department_id=(
                        request_param.department_id
                        if request_param.department_id is not None
                        and len(request_param.department_id) > 0
                        else None
                    ),
                    title=drive_folder["name"],
                    status="ready",
                ),
            )
            queues = [
                {
                    "job_id": job.id,
                    "file_id": file["id"],
                    "file_name": file["name"],
                    "status": "unchecked",
                }
                for file in drive_files
            ]
            db.execute(BulkUploadQueue.__table__.insert(), queues)
            db.commit()
        except Exception as e:
            db.rollback()
            cloud_logger.log_exception(e)
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )

        return JSONResponse(content={"data": "登録完了"}, status_code=200)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


class GetBulkUploadJobsResponse(BaseSchema):
    job_id: int
    title: str
    company_name: str
    status: str
    created_at: datetime
    finished_at: Optional[datetime]


@router.get(
    "/bulk_upload_jobs",
    response_model=List[GetBulkUploadJobsResponse],
)
def get_bulk_upload_jobs(
    *,
    db: Session = Depends(deps.get_db),
    _current_user: User = Depends(deps.is_manager_and_more),
) -> Any:
    try:
        jobs = crud.bulk_upload_job.find_jobs(db=db)
        data = [
            GetBulkUploadJobsResponse(
                job_id=job.id,
                title=job.title,
                company_name=job.company.name,
                status=job.status,
                created_at=job.created_at,
                finished_at=job.finished_at,
            )
            for job in jobs
        ]
        return data
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
