from typing import Any, Dict, Union, Optional

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import Sds
from app.schemas.file import SdsCreate, SdsUpdate


class CRUDSds(CRUDBase[Sds, SdsCreate, SdsUpdate]):
    def get_sds(self, db: Session, *, uuid: str) -> Optional[Sds]:
        return (
            db.query(Sds)
            .filter(Sds.uuid == uuid)
            .filter(Sds.deleted_at.is_(None))
            .first()
        )

    def update(
        self,
        db: Session,
        *,
        db_obj: Sds,
        obj_in: SdsUpdate,
    ) -> Sds:
        sds: Optional[Sds] = (
            db.query(Sds)
            .filter(Sds.uuid == db_obj.uuid)
            .filter(Sds.deleted_at.is_(None))
            .first()
        )
        if sds is None:
            raise Exception

        sds.uuid = obj_in.uuid
        sds.company_id = obj_in.company_id
        sds.data = obj_in.data
        sds.file_id = obj_in.file_id
        sds.whole_text = obj_in.whole_text
        sds.company_name = obj_in.company_name
        sds.product_name = obj_in.product_name

        db.commit()
        db.refresh(sds)

        return sds


sds = CRUDSds(Sds)
