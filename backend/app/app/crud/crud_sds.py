import datetime
from typing import List, Optional

from sqlalchemy.orm import Session, joinedload

from app.constant.enum import StatusId
from app.crud.base import CRUDBase
from app.models import Sds, File, User
from app.schemas.file import SdsCreate, SdsUpdate


class CRUDSds(CRUDBase[Sds, SdsCreate, SdsUpdate]):
    def get_sds(self, db: Session, *, uuid: str) -> Optional[Sds]:
        return (
            db.query(Sds)
            .filter(Sds.uuid == uuid)
            .filter(Sds.deleted_at.is_(None))
            .first()
        )

    def get_sdses(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 15,
        status_id_list: list[int] = StatusId.to_list(),
    ) -> List[Sds]:
        return (
            db.query(Sds)
            .filter(Sds.file_id == File.uuid)
            .filter(Sds.deleted_at.is_(None))
            .filter(Sds.status_id.in_(status_id_list))
            .options(
                joinedload(Sds.file).options(
                    joinedload(File.user).load_only(User.uuid, User.email, User.name)
                )
            )
            .order_by(Sds.created_at.asc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_company_sdses(
        self,
        db: Session,
        *,
        company_id: str,
        status_id_list: list[int] = StatusId.to_list(),
    ) -> List[Sds]:
        return (
            db.query(Sds)
            .filter(Sds.company_id == company_id)
            .filter(Sds.file_id == File.uuid)
            .filter(Sds.deleted_at.is_(None))
            .filter(Sds.status_id.in_(status_id_list))
            .options(joinedload(Sds.file))
            .order_by(Sds.created_at.desc())
            .all()
        )

    def count_company_sdses(
        self,
        db: Session,
        *,
        company_id: str,
        status_id_list: list[int] = StatusId.to_list(),
    ) -> int:
        return (
            db.query(Sds)
            .filter(Sds.company_id == company_id)
            .filter(Sds.file_id == File.uuid)
            .filter(Sds.deleted_at.is_(None))
            .filter(Sds.status_id.in_(status_id_list))
            .options(joinedload(Sds.file))
            .order_by(Sds.created_at.desc())
            .count()
        )

    def create(self, db: Session, *, obj_in: SdsCreate) -> Sds:
        db_obj = Sds(
            uuid=obj_in.uuid,
            name=obj_in.name,
            timestamp=obj_in.timestamp,
            company_id=obj_in.company_id,
            company_name=obj_in.company_name,
            status_id=obj_in.status_id,
            note=obj_in.note,
            updated_by=obj_in.updated_by,
            file_id=obj_in.file_id,
            data=obj_in.data,
            published_at=obj_in.published_at,
            revised_at=obj_in.revised_at,
            deleted_at=obj_in.deleted_at,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)

        db_obj.file
        return db_obj

    def create_bulk(self, db: Session, *, list_obj_in: list[SdsCreate]) -> list[Sds]:
        list_db_obj = [
            Sds(
                uuid=obj_in.uuid,
                name=obj_in.name,
                timestamp=obj_in.timestamp,
                company_id=obj_in.company_id,
                company_name=obj_in.company_name,
                status_id=obj_in.status_id,
                note=obj_in.note,
                updated_by=obj_in.updated_by,
                file_id=obj_in.file_id,
                data=obj_in.data,
                published_at=obj_in.published_at,
                revised_at=obj_in.revised_at,
                deleted_at=obj_in.deleted_at,
            )
            for obj_in in list_obj_in
        ]

        db.add_all(list_db_obj)
        db.commit()
        db.close()
        return list_db_obj

    def update(
        self,
        db: Session,
        *,
        db_obj: Sds,
        obj_in: SdsUpdate,
    ) -> Sds:
        sds = (
            db.query(Sds)
            .filter(Sds.uuid == db_obj.uuid)
            .filter(Sds.deleted_at.is_(None))
            .first()
        )
        if sds is None:
            raise Exception

        sds.name = obj_in.name
        sds.company_id = obj_in.company_id
        sds.updated_by = obj_in.updated_by
        sds.timestamp = obj_in.timestamp
        sds.published_at = obj_in.published_at
        sds.revised_at = obj_in.revised_at
        sds.status_id = obj_in.status_id
        sds.deleted_at = obj_in.deleted_at
        sds.note = obj_in.note
        sds.data = obj_in.data
        sds.file_id = obj_in.file_id
        sds.company_name = obj_in.company_name

        db.commit()
        db.refresh(sds)

        return sds

    def updateDeletedAtBulk(
        self,
        db: Session,
        *,
        uuid_list: list[str],
        company_id: str,
        deleted_at: datetime.datetime,
    ) -> List[Sds]:
        sdss = (
            db.query(Sds)
            .filter(Sds.uuid.in_(uuid_list))
            .filter(Sds.company_id == company_id)
            .filter(Sds.deleted_at.is_(None))
            .all()
        )

        for sds in sdss:
            sds.deleted_at = deleted_at
            sds.file.deleted_at = deleted_at

        db.commit()

        return sdss


sds = CRUDSds(Sds)
