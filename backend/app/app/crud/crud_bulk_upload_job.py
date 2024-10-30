from sqlalchemy import and_
from app.crud.base import CRUDBase
from sqlalchemy.orm import Session
from typing import List
from app.models.bulk_upload_job import BulkUploadJob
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
    def find_by_sds_id(self, db: Session, *, sds_id: str) -> List[BulkUploadJob]:
        return (
            db.query(BulkUploadJob)
            .filter(BulkUploadJob.sds_id == sds_id)
            .order_by(BulkUploadJob.created_at.asc())
            .all()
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


bulk_upload_job = CRUDBulkUploadJob(BulkUploadJob)
