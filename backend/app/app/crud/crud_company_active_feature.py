from typing import List

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import CompanyActiveFeature


class CRUDCompanyActiveFeature(CRUDBase[CompanyActiveFeature, None, None]):
    def create_bulk(self, db: Session, *, company_id: str, company_features: List[str]):
        list_db_in = [CompanyActiveFeature(
            company_id=company_id,
            company_feature_id=feature,
        ) for feature in company_features]
        db.add_all(list_db_in)
        db.flush()

    def delete_all_by_company_id(
        self, db: Session, *, company_id: str
    ):
        (db.query(CompanyActiveFeature)
         .filter(CompanyActiveFeature.company_id == company_id)
         .delete(synchronize_session='fetch'))
        db.flush()

company_active_feature = CRUDCompanyActiveFeature(CompanyActiveFeature)
