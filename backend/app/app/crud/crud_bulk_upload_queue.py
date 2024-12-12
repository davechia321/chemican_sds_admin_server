from app.crud.base import CRUDBase
from app.models.bulk_upload_queue import BulkUploadQueue
from app.schemas.bulk_upload_queue import (
    BulkUploadQueueBase,
    BulkUploadQueueCreate,
)


class CRUDBulkUploadQueue(
    CRUDBase[
        BulkUploadQueue,
        BulkUploadQueueBase,
        BulkUploadQueueCreate,
    ]
):
    pass

bulk_upload_queue = CRUDBulkUploadQueue(BulkUploadQueue)
