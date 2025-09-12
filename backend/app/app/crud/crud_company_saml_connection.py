from typing import List, Optional

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import CompanySamlConnection
from app.schemas.company_saml_connection import CompanySAMLConnectionCreate


class CRUDCompanySamlConnection(CRUDBase[CompanySamlConnection, None, None]):
    def create(self, db: Session, *, company_saml_connection: CompanySAMLConnectionCreate) -> Optional[CompanySamlConnection]:
        obj_in = CompanySamlConnection(
            company_id=company_saml_connection.company_id,
            clerk_org_id= company_saml_connection.clerk_org_id,
            domains= company_saml_connection.domains,
        )
        db.add(obj_in)
        db.flush()

        return obj_in

company_saml_connection = CRUDCompanySamlConnection(CompanySamlConnection)
