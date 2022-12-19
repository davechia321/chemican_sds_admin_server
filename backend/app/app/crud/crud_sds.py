import datetime
from typing import List, Optional

from sqlalchemy.orm import Session, joinedload

from app.constant.enum import StatusId
from app.crud.base import CRUDBase
from app.models import Sds, User, AssistantLog, SdsProduct
from app.schemas.sds import SdsCreate, SdsUpdate


class CRUDSds(CRUDBase[Sds, SdsCreate, SdsUpdate]):
    def get_sds(self, db: Session, *, uuid: str) -> Optional[Sds]:
        return (
            db.query(Sds)
            .filter(Sds.uuid == uuid)
            .filter(Sds.deleted_at.is_(None))
            .options(joinedload(Sds.sds_products))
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
            .filter(Sds.deleted_at.is_(None))
            .filter(Sds.status_id.in_(status_id_list))
            .options(
                joinedload(Sds.assistant_logs).options(
                    joinedload(AssistantLog.user).load_only(
                        User.uuid, User.email, User.name
                    )
                )
            )
            .options(joinedload(Sds.sds_products))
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
            .filter(Sds.deleted_at.is_(None))
            .filter(Sds.status_id.in_(status_id_list))
            .options(joinedload(Sds.sds_products))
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
            .filter(Sds.deleted_at.is_(None))
            .filter(Sds.status_id.in_(status_id_list))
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
            data=obj_in.data,
            published_at=obj_in.published_at,
            revised_at=obj_in.revised_at,
            deleted_at=obj_in.deleted_at,
            sds_products=[
                SdsProduct(name=p.name, sds_id=p.sds_id) for p in obj_in.sds_products
            ],
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)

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
                data=obj_in.data,
                published_at=obj_in.published_at,
                revised_at=obj_in.revised_at,
                deleted_at=obj_in.deleted_at,
                sds_products=[
                    SdsProduct(name=p.name, sds_id=p.sds_id)
                    for p in obj_in.sds_products
                ],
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
            .options(joinedload(Sds.sds_products))
            .first()
        )
        if sds is None:
            raise Exception

        db.query(SdsProduct).filter(SdsProduct.sds_id == obj_in.uuid).delete()
        db.flush()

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
        sds.company_name = obj_in.company_name
        sds.sds_products = [
            SdsProduct(name=p.name, sds_id=p.sds_id) for p in obj_in.sds_products
        ]

        db.flush()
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
        sdses = (
            db.query(Sds)
            .filter(Sds.uuid.in_(uuid_list))
            .filter(Sds.company_id == company_id)
            .filter(Sds.deleted_at.is_(None))
            .options(joinedload(Sds.sds_products))
            .all()
        )

        for sds in sdses:
            sds.deleted_at = deleted_at

            for sds_product in sds.sds_products:
                sds_product.deleted_at = deleted_at

        db.commit()

        return sdses


sds = CRUDSds(Sds)
