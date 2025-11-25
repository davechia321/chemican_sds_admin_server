from typing import List

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import CompanyFeatureEnforce2FA
from app.models.company import Company


class CRUDCompanyFeatureEnforce2FA(CRUDBase[CompanyFeatureEnforce2FA, None, None]):
    def disable_feature(
        self,
        db: Session,
        company_id: str,
    ) -> None:
        
        feature = db.query(CompanyFeatureEnforce2FA).filter(CompanyFeatureEnforce2FA.company_id == company_id).first()
            
        if feature:
            db.delete(feature)
            db.flush()
            
company_feature_enforce_2fa = CRUDCompanyFeatureEnforce2FA(CompanyFeatureEnforce2FA)
