from typing import Optional, List

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.sds_type import SdsType
from app.schemas.sds_type import (
    SdsTypeBase,
    SdsTypeCreate,
    SdsTypeUpdate,
    SdsTypeDelete,
)


class CRUDSdsType(CRUDBase[SdsType, SdsTypeBase, SdsTypeCreate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[SdsType]:
        data = (
            db.query(SdsType)
            .filter(SdsType.id == id)
            .filter(SdsType.deleted_at.is_(None))  # noqa
            .first()
        )
        return data

    def get_by_sds_id(self, db: Session, *, sds_id: str,) -> Optional[SdsType]:
        return (
            db.query(SdsType)
            .filter(SdsType.sds_id == sds_id)
            .filter(SdsType.deleted_at.is_(None))  # noqa
            .first()
        )

    def create(self, db: Session, *, obj_in: SdsTypeCreate) -> SdsType:
        db_obj = SdsType(
            sds_id=obj_in.sds_id,
            language_id=obj_in.language_id,
            is_embedded=obj_in.is_embedded,
            fee=obj_in.fee,
            deleted_at=None,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(self, db: Session, *, sds_id: str, obj_in: SdsTypeUpdate,) -> SdsType:
        sds_type: Optional[SdsType] = (
            db.query(SdsType)
            .filter(SdsType.sds_id == sds_id)
            .filter(SdsType.deleted_at.is_(None))  # noqa
            .first()
        )
        if sds_type is None:
            raise Exception

        sds_type.sds_id = obj_in.sds_id
        sds_type.language_id = obj_in.language_id
        sds_type.is_embedded = obj_in.is_embedded
        sds_type.fee = obj_in.fee

        db.commit()
        db.refresh(sds_type)

        return sds_type

    def delete(self, db: Session, *, sds_id: str, obj_in: SdsTypeDelete,) -> SdsType:
        sds_type: Optional[SdsType] = (
            db.query(SdsType)
            .filter(SdsType.sds_id == sds_id)
            .filter(SdsType.deleted_at.is_(None))  # noqa
            .first()
        )
        if sds_type is None:
            raise Exception

        sds_type.deleted_at = obj_in.deleted_at

        db.commit()
        db.refresh(sds_type)

        return sds_type


sds_type = CRUDSdsType(SdsType)
