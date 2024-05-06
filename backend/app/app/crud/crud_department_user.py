from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import DepartmentUser
from app.models.department import Department
from app.schemas import DepartmentUserCreate


class CRUDDepartmentUser(CRUDBase[DepartmentUser, DepartmentUserCreate, None]):
    def create(self, db: Session, *, obj_in: DepartmentUserCreate) -> DepartmentUser:
        db_obj = DepartmentUser(
            department_id=obj_in.department_id,
            user_id=obj_in.user_id,
        )
        db.add(db_obj)
        db.flush()

        return db_obj

    def create_bulk(self, db: Session, *, list_obj_in: list[DepartmentUserCreate]) -> list[DepartmentUser]:
        list_db_in = [DepartmentUser(
            department_id=d.department_id,
            user_id=d.user_id,
        ) for d in list_obj_in]
        db.add_all(list_db_in)
        db.flush()

        return list_db_in

    def delete_all_by_user_id(
            self, db: Session, *, user_id: str
    ) -> None:
        db.query(DepartmentUser).filter(DepartmentUser.user_id == user_id).delete(synchronize_session='fetch')
        db.flush()

    def delete_by_department_uuids(self, db: Session, department_uuids: list[str]):
        db.query(DepartmentUser).filter(
            DepartmentUser.department_id.in_(department_uuids)
        ).delete()

        db.flush()


department_user = CRUDDepartmentUser(DepartmentUser)
