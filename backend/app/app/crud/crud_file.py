import datetime
from typing import List, Optional

from sqlalchemy.orm import Session, joinedload, load_only

from app.constant.enum import StatusId
from app.crud.base import CRUDBase
from app.models import AssistantLog, File, Sds, User
from app.schemas.file import FileCreate, FileUpdate


class CRUDFile(CRUDBase[File, FileCreate, FileUpdate]):
    def get_files(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 15,
        status_id_list: list[int] = [
            StatusId.PROCESSING,
            StatusId.ANALIZED,
            StatusId.ASSISTANT_CHECKING,
            StatusId.PROCESSED,
            StatusId.COMPLETED,
            StatusId.ERROR,
        ],
    ) -> List[File]:
        return (
            db.query(File)
            .filter(File.uuid == Sds.file_id)
            .filter(File.deleted_at.is_(None))
            .filter(File.status_id.in_(status_id_list))
            .options(joinedload(File.sds))
            .options(
                joinedload(File.assistant_logs).options(
                    joinedload(AssistantLog.user).load_only(
                        User.uuid, User.email, User.name
                    )
                )
            )
            .order_by(File.created_at.asc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_company_files(
        self,
        db: Session,
        *,
        company_id: str,
        query: str = "(.*.*)",
        status_id_list: list[int] = [
            StatusId.PROCESSING,
            StatusId.ANALIZED,
            StatusId.ASSISTANT_CHECKING,
            StatusId.PROCESSED,
            StatusId.COMPLETED,
            StatusId.ERROR,
        ],
    ) -> List[File]:
        return (
            db.query(File)
            .filter(File.company_id == company_id)
            .filter(File.uuid == Sds.file_id)
            .filter(Sds.whole_text.regexp_match(query))
            .filter(File.deleted_at.is_(None))
            .filter(File.status_id.in_(status_id_list))
            .options(joinedload(File.sds))
            .order_by(File.created_at.desc())
            .all()
        )

    def count_company_files(
        self,
        db: Session,
        *,
        company_id: str,
        query: str = "(.*.*)",
        status_id_list: list[int] = [
            StatusId.PROCESSING,
            StatusId.ANALIZED,
            StatusId.ASSISTANT_CHECKING,
            StatusId.PROCESSED,
            StatusId.COMPLETED,
            StatusId.ERROR,
        ],
    ) -> int:
        return (
            db.query(File)
            .filter(File.company_id == company_id)
            .filter(File.uuid == Sds.file_id)
            .filter(Sds.whole_text.regexp_match(query))
            .filter(File.deleted_at.is_(None))
            .filter(File.status_id.in_(status_id_list))
            .count()
        )

    def get_file(self, db: Session, *, uuid: str) -> Optional[File]:
        return (
            db.query(File)
            .filter(File.uuid == uuid)
            .filter(File.deleted_at.is_(None))
            .options(
                joinedload(File.assistant_logs).options(
                    joinedload(AssistantLog.user).load_only(
                        User.uuid, User.email, User.name
                    )
                )
            )
            .first()
        )

    def create(self, db: Session, *, obj_in: FileCreate) -> File:
        db_obj = File(
            uuid=obj_in.uuid,
            name=obj_in.name,
            company_id=obj_in.company_id,
            user_id=obj_in.user_id,
            timestamp=obj_in.timestamp,
            published_at=obj_in.published_at,
            revised_at=obj_in.revised_at,
            status_id=obj_in.status_id,
            deleted_at=obj_in.deleted_at,
            country=obj_in.country,
            note=obj_in.note,
            sds=Sds(
                uuid=obj_in.sds.uuid,
                company_id=obj_in.sds.company_id,
                file_id=obj_in.sds.file_id,
                data=obj_in.sds.data,
                deleted_at=obj_in.sds.deleted_at,
                whole_text=obj_in.sds.whole_text,
                product_name=obj_in.sds.product_name,
            ),
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)

        db_obj.sds
        return db_obj

    def create_bulk(self, db: Session, *, list_obj_in: list[FileCreate]) -> list[File]:
        list_db_obj = [
            File(
                uuid=obj.uuid,
                name=obj.name,
                company_id=obj.company_id,
                user_id=obj.user_id,
                timestamp=obj.timestamp,
                published_at=obj.published_at,
                revised_at=obj.revised_at,
                status_id=obj.status_id,
                deleted_at=obj.deleted_at,
                country=obj.country,
                note=obj.note,
                sds=Sds(
                    uuid=obj.sds.uuid,
                    company_id=obj.sds.company_id,
                    file_id=obj.sds.file_id,
                    data=obj.sds.data,
                    deleted_at=obj.sds.deleted_at,
                    whole_text=obj.sds.whole_text,
                    product_name=obj.sds.product_name,
                ),
            )
            for obj in list_obj_in
        ]

        db.add_all(list_db_obj)
        db.commit()
        db.close()
        return list_db_obj

    def update(
        self,
        db: Session,
        *,
        db_obj: File,
        obj_in: FileUpdate,
    ) -> File:
        file = (
            db.query(File)
            .filter(File.uuid == db_obj.uuid)
            .filter(File.deleted_at.is_(None))
            .first()
        )
        if file is None:
            raise Exception

        file.uuid = obj_in.uuid
        file.name = obj_in.name
        file.company_id = obj_in.company_id
        file.user_id = obj_in.user_id
        file.timestamp = obj_in.timestamp
        file.published_at = obj_in.published_at
        file.revised_at = obj_in.revised_at
        file.status_id = obj_in.status_id
        file.deleted_at = obj_in.deleted_at
        file.country = obj_in.country
        file.note = obj_in.note

        file.sds.uuid = obj_in.sds.uuid
        file.sds.company_id = obj_in.sds.company_id
        file.sds.file_id = obj_in.sds.file_id
        file.sds.data = obj_in.sds.data
        file.sds.deleted_at = obj_in.sds.deleted_at
        file.sds.whole_text = obj_in.sds.whole_text
        file.sds.company_name = obj_in.sds.company_name
        file.sds.product_name = obj_in.sds.product_name

        db.commit()
        db.refresh(file)

        return file

    def updateDeletedAtBulk(
        self,
        db: Session,
        *,
        uuid_list: list[str],
        company_id: str,
        deleted_at: datetime.datetime,
    ) -> List[File]:
        files = (
            db.query(File)
            .filter(File.uuid.in_(uuid_list))
            .filter(File.company_id == company_id)
            .filter(File.deleted_at.is_(None))
            .all()
        )

        for file in files:
            file.deleted_at = deleted_at
            file.sds.deleted_at = deleted_at

        db.commit()

        return files


file = CRUDFile(File)
