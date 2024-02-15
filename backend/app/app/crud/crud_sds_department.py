import uuid

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import SdsDepartment
from app.schemas.sds_department import SdsDepartmentCreate


class CRUDSdsDepartment(CRUDBase[SdsDepartment, SdsDepartmentCreate, None]):
    def count_by_department_id(self, db: Session, *, department_id: str) -> int:
        return db.query(SdsDepartment).filter(SdsDepartment.department_id == department_id).count()

    def create_bulk(self, db: Session, *, list_obj_in: list[SdsDepartmentCreate]) -> list[SdsDepartment]:
        list_db_obj = [
            SdsDepartment(
                uuid=obj_in.uuid if obj_in.uuid is not None else str(uuid.uuid4()),
                department_id=obj_in.department_id,
                sds_id=obj_in.sds_id,
            )
            for obj_in in list_obj_in
        ]
        db.add_all(list_db_obj)
        db.flush()
        return list_db_obj


sds_department = CRUDSdsDepartment(SdsDepartment)
