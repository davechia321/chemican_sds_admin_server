import uuid

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import DepartmentUser
from app.schemas import DepartmentUserCreate


class CRUDDepartmentUser(CRUDBase[DepartmentUser, DepartmentUserCreate, None]):
    def count_by_department_id(self, db: Session, *, department_id: str) -> int:
        return db.query(DepartmentUser).filter(DepartmentUser.department_id == department_id).count()

    def create(self, db: Session, *, obj_in: DepartmentUserCreate) -> DepartmentUser:
        id = obj_in.uuid if obj_in.uuid is not None else str(uuid.uuid4())
        db_obj = DepartmentUser(
            uuid=id,
            department_id=obj_in.department_id,
            user_id=obj_in.user_id,
        )
        db.add(db_obj)
        db.flush()

        return db_obj

    def delete_all_by_user_id(
            self, db: Session, *, user_id: str
    ) -> None:
        db.query(DepartmentUser).filter(DepartmentUser.user_id == user_id).delete(synchronize_session='fetch')
        db.flush()


department_user = CRUDDepartmentUser(DepartmentUser)
