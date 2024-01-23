import uuid

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import DepartmentUser
from app.schemas import DepartmentUserCreate


class CRUDDepartmentUser(CRUDBase[DepartmentUser, DepartmentUserCreate, None]):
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

    def delete(
            self, db: Session, *, uuid: str
    ) -> DepartmentUser:
        du = (
            db.query(DepartmentUser)
            .filter(DepartmentUser.uuid == uuid)
            .first()
        )
        if du is None:
            raise Exception

        db.delete(du)
        db.flush()

        return du


department_user = CRUDDepartmentUser(DepartmentUser)
