from datetime import datetime
from sqlalchemy import and_
from app.crud.base import CRUDBase
from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.bulk_upload_job import BulkUploadJob
from app.models.bulk_upload_queue import BulkUploadQueue
from app.models.company import Company
from app.schemas.bulk_upload_job import (
    BulkUploadJobBase,
    BulkUploadJobCreate,
)


class CRUDBulkUploadJob(
    CRUDBase[
        BulkUploadJob,
        BulkUploadJobBase,
        BulkUploadJobCreate,
    ]
):
    def unscope_find_by_folder_id(
        self, db: Session, *, folder_id: str
    ) -> Optional[BulkUploadJob]:
        return (
            db.query(BulkUploadJob).filter(BulkUploadJob.folder_id == folder_id).first()
        )

    def find_jobs(self, db: Session) -> List[BulkUploadJob]:
        return (
            db.query(BulkUploadJob)
            .join(
                Company,
                and_(
                    Company.uuid == BulkUploadJob.company_id,
                    Company.deleted_at.is_(None),
                ),
            )
            .filter(BulkUploadJob.deleted_at.is_(None))
            .order_by(BulkUploadJob.created_at.desc(), BulkUploadJob.finished_at.desc())
            .all()
        )

    def delete(self, db: Session, *, id: int, deleted_at: datetime) -> BulkUploadJob:
        job = (
            db.query(BulkUploadJob)
            .filter(BulkUploadJob.id == id)
            .filter(BulkUploadJob.deleted_at.is_(None))
            .first()
        )
        if job is None:
            raise Exception

        job.deleted_at = deleted_at
        # キューテーブルのレコードは物理削除
        queue_ids = [queue.id for queue in job.queues]
        db.execute(BulkUploadQueue.__table__.delete().where(BulkUploadQueue.id.in_(queue_ids)))

        return job


bulk_upload_job = CRUDBulkUploadJob(BulkUploadJob)
