from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import SdsDepartment
from app.schemas.sds_department import SdsDepartmentCreate


class CRUDSdsDepartment(CRUDBase[SdsDepartment, SdsDepartmentCreate, None]):
    def create_bulk(self, db: Session, *, list_obj_in: list[SdsDepartmentCreate]) -> list[SdsDepartment]:
        list_db_obj = [
            SdsDepartment(
                department_id=obj_in.department_id,
                sds_id=obj_in.sds_id,
            )
            for obj_in in list_obj_in
        ]
        db.add_all(list_db_obj)
        db.flush()
        return list_db_obj

    def delete_by_department_uuids(self, db: Session, department_uuids: list[str]):
        db.query(SdsDepartment).filter(
            SdsDepartment.department_id.in_(department_uuids)
        ).delete()

        db.flush()


sds_department = CRUDSdsDepartment(SdsDepartment)
