import uuid

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import Department
from app.schemas.department import DepartmentCreate, DepartmentUpdate


class CRUDDepartment(CRUDBase[Department, DepartmentCreate, DepartmentUpdate]):

    def get_all_by_company_id(self, db: Session, *, company_id: str) -> list:
        return (
            db.query(Department)
            .filter(Department.company_id == company_id)
            .order_by(Department.created_at.asc())
            .all()
        )

    def create(self, db: Session, *, obj_in: DepartmentCreate) -> Department:
        id = obj_in.uuid if obj_in.uuid is not None else str(uuid.uuid4())
        db_obj = Department(
            uuid=id,
            name=obj_in.name,
            company_id=obj_in.company_id,
        )
        db.add(db_obj)
        db.flush()

        return db_obj

    def update(
            self, db: Session, *, db_obj: Department, obj_in: DepartmentUpdate,
    ) -> Department:
        dept = (
            db.query(Department)
            .filter(Department.uuid == db_obj.uuid)
            .filter(Department.company_id == db_obj.company_id)
            .first()
        )
        if dept is None:
            raise Exception

        dept.name = obj_in.name

        db.flush()
        return dept

    def delete(
            self, db: Session, *, uuid: str, company_id: str
    ) -> Department:
        dept = (
            db.query(Department)
            .filter(Department.uuid == uuid)
            .filter(Department.company_id == company_id)
            .first()
        )
        if dept is None:
            raise Exception

        db.delete(dept)
        db.flush()

        return dept


department = CRUDDepartment(Department)
