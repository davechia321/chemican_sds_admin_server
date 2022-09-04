from typing import Any, Dict, Optional, Union

from sqlalchemy.orm import Session
from sqlalchemy import Column, String

from app.crud.base import CRUDBase
from app.models.company import Company
from app.schemas.company import CompanyCreate, CompanyUpdate


class CRUDCompany(CRUDBase[Company, CompanyCreate, CompanyUpdate]):
    def get_by_uuid(self, db: Session, *, uuid: str) -> Optional[Company]:
        return db.query(Company).filter(Company.uuid == uuid).first()

    def create(self, db: Session, *, obj_in: CompanyCreate) -> Company:
        db_obj = Company(
            uuid = obj_in.uuid,
            name = obj_in.name,
            customer_id = obj_in.customer_id,
            plan_id = obj_in.plan_id,
            next_paid_at = obj_in.next_paid_at,
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(
        self, db: Session, *, db_obj: Company, obj_in: Union[CompanyUpdate, Dict[str, Any]]
    ) -> Company:
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.dict(exclude_unset=True)
        return super().update(db, db_obj=db_obj, obj_in=update_data)


company = CRUDCompany(Company)
