import json
import pprint
from typing import List
from google.oauth2 import service_account
from googleapiclient.discovery import build
from app.core.config import settings
from googleapiclient.errors import HttpError
from app.schemas.base import BaseSchema
from returns.result import Result, Failure, Success

MIME_TYPE_FOLDER = "application/vnd.google-apps.folder"


bulkupload_credentials = service_account.Credentials.from_service_account_info(
    json.loads(settings.GOOGLE_BULK_UPLOAD_CREDENTIALS)
)


class DriveFileResult(BaseSchema):
    kind: str
    id: str
    name: str
    mime_type: str


def drive_api_client(credentials: service_account.Credentials):
    return build(
        "drive",
        "v3",
        credentials=credentials,
        cache_discovery=False,  # file_cache is only supported with oauth2client<4.0.0 の回避
    )


class GoogleDrive:
    def __init__(
        self, credentials: service_account.Credentials = bulkupload_credentials
    ) -> None:
        self.credentials = credentials
        self.drive_service = drive_api_client(credentials)

    def get_file(self, file_id: str) -> Result[DriveFileResult, str]:
        try:
            response = self.drive_service.files().get(fileId=file_id).execute()
            return Success(
                DriveFileResult(
                    kind=response.get("kind"),
                    id=response.get("id"),
                    name=response.get("name"),
                    mime_type=response.get("mimeType"),
                )
            )
        except HttpError as e:
            pprint.pp(e)
            return Failure(e.error_details[0].get("message"))
        except Exception as e:
            pprint.pp(e)
            return Failure(f"予期せぬエラーが発生しました: {e}")

    # Driveフォルダのファイル一覧を取得
    def get_files(self, folder_id: str) -> Result[List[DriveFileResult], str]:
        try:
            q = f"'{folder_id}' in parents and trashed = false"
            files: List[DriveFileResult] = []
            nextPageToken: str = None
            while True:
                response = (
                    self.drive_service.files()
                    .list(
                        includeItemsFromAllDrives=True,
                        includeTeamDriveItems=True,
                        q=q,
                        pageSize=1000,
                        supportsAllDrives=True,
                        fields="nextPageToken, files(mimeType,id,name,kind)",
                        pageToken=nextPageToken,
                    )
                    .execute()
                )
                if response.get("files") is None:
                    break
                files += response.get("files")
                if response.get("nextPageToken") is not None:
                    nextPageToken = response.get("nextPageToken")
                else:
                    break
            return Success(files)
        except HttpError as e:
            pprint.pp(e)
            return Failure(e.error_details[0].get("message"))
        except Exception as e:
            pprint.pp(e)
            return Failure(f"予期せぬエラーが発生しました: {e}")
