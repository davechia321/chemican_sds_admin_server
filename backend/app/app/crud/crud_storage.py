import datetime
from io import BytesIO
from typing import Any

from google.cloud import storage

from app.core.config import settings


def upload(
    filebytes: bytes,
    bucket: str = "sds-scan-dev",
    path: str = "path/to/file.pdf",
    metadata={},
    content_type="application/pdf",
) -> None:
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket)

    blob = bucket.blob(path)
    blob.metadata = metadata

    blob.upload_from_file(BytesIO(filebytes), content_type=content_type)

    return


def get_signed_url(
    filepath: str = "path/to/file.pdf",
    filename: str = "timestamp.filename.pdf",
    expiration=3,
) -> str:
    storage_client = storage.Client()
    bucket = storage_client.bucket(settings.GOOGLE_STORAGE_BUCKET)

    # Cloud Storageから署名付きURLを取得
    blob = bucket.blob(filepath)
    url = blob.generate_signed_url(
        version="v4",
        expiration=datetime.timedelta(minutes=expiration),
        method="GET",
        response_type=f"content-disposition=inline;filename={filename}",
    )
    return url


def put_signed_url(
    metadata: Any,
    filepath: str = "path/to/file.pdf",
    filename: str = "timestamp.filename.pdf",
) -> str:
    storage_client = storage.Client()
    bucket = storage_client.bucket(settings.GOOGLE_STORAGE_BUCKET)

    # Cloud Storageから署名付きURLを取得
    blob = bucket.blob(filepath)
    url = blob.generate_signed_url(
        version="v4",
        expiration=datetime.timedelta(minutes=3),
        method="PUT",
        response_type=f"content-disposition=inline;filename={filename}",
        headers=metadata,
    )
    return url


def get_file(
    filepath: str = "path/to/file.pdf", filename: str = "timestamp.filename.pdf"
) -> bytes:
    storage_client = storage.Client()
    bucket = storage_client.bucket(settings.GOOGLE_STORAGE_BUCKET)

    # Cloud Storageからfileをbytes形式で取得
    blob = bucket.blob(filepath)

    content = blob.download_as_bytes()
    return content
