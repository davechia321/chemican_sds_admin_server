from datetime import datetime, timezone
from typing import Optional

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import CompanySamlConnection, User
from app.schemas.company_saml_connection import (
    CompanySAMLConnectionCreate,
    CompanySAMLConnectionUpdate,
)


class CRUDCompanySamlConnection(CRUDBase[CompanySamlConnection, None, None]):
    def create(
        self, db: Session, *, obj_in: CompanySAMLConnectionCreate
    ) -> Optional[CompanySamlConnection]:
        obj_in_data = CompanySamlConnection(
            company_id=obj_in.company_id,
            clerk_org_id=obj_in.clerk_org_id,
            domains=obj_in.domains,
            saml_type=obj_in.saml_type,
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc),
        )
        db.add(obj_in_data)
        (
            db.query(User)
            .filter(
                User.company_id == obj_in.company_id,
                User.is_active.is_(False),
            )
            .update(
                {
                    User.is_active: True,
                    User.updated_at: datetime.now(timezone.utc),
                },
            )
        )
        db.flush()

        return obj_in_data

    def update(
        self,
        db: Session,
        db_obj: CompanySamlConnection,
        obj_in: CompanySAMLConnectionUpdate,
    ):
        for field, value in obj_in.dict(exclude_unset=True).items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        db.flush()
        return db_obj

    def remove(self, db: Session, id: int):
        obj = db.query(CompanySamlConnection).get(id)
        if obj:
            db.delete(obj)
            db.flush()
        return obj

    def get_by_company_id(
        self, db: Session, *, company_id: str
    ) -> Optional[CompanySamlConnection]:
        return (
            db.query(CompanySamlConnection)
            .filter(CompanySamlConnection.company_id == company_id)
            .first()
        )


company_saml_connection = CRUDCompanySamlConnection(CompanySamlConnection)
