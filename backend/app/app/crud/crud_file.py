from typing import Any, Dict, Optional, Union, List

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.file import File
from app.schemas.file import FileCreate, FileUpdate


class CRUDFile(CRUDBase[File, FileCreate, FileUpdate]):
    def get_company_files(
        self, db: Session, *, company_id: str
    ) -> Optional[List[File]]:
        return (
            db.query(File)
            .filter(File.company_id == company_id)
            .filter(File.deleted_at.is_(None))
            .all()
        )

    def get_file(self, db: Session, *, uuid: str) -> File:
        return (
            db.query(File)
            .filter(File.uuid == uuid)
            .filter(File.deleted_at.is_(None))
            .first()
        )

    def create(self, db: Session, *, obj_in: FileCreate) -> File:
        db_obj = File(
            uuid=obj_in.uuid,
            name=obj_in.name,
            company_id=obj_in.company_id,
            timestamp=obj_in.timestamp,
            published_at=obj_in.published_at,
            deleted_at=obj_in.deleted_at,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def create_bulk(
        self, db: Session, *, list_obj_in: list[FileCreate]
    ) -> list[FileCreate]:
        list_db_obj = [
            File(
                uuid=obj.uuid,
                name=obj.name,
                company_id=obj.company_id,
                timestamp=obj.timestamp,
                published_at=obj.published_at,
                deleted_at=obj.deleted_at,
            )
            for obj in list_obj_in
        ]

        db.add_all(list_db_obj)
        db.commit()
        return list_db_obj

    def update(
        self,
        db: Session,
        *,
        db_obj: File,
        obj_in: Union[FileUpdate, Dict[str, Any]],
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
        file.timestamp = obj_in.timestamp
        file.published_at = obj_in.published_at
        file.deleted_at = obj_in.deleted_at

        db.commit()
        db.refresh(file)

        return file


file = CRUDFile(File)
