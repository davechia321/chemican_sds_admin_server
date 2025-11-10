from typing import List

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import ComnayFeatureEnforce2FA
from app.models.company import Company


class CRUDCompanyFeatureEnforce2FA(CRUDBase[ComnayFeatureEnforce2FA, None, None]):
    def disable_feature(
        self,
        db: Session,
        company_id: str,
    ) -> None:
        
        feature = db.query(ComnayFeatureEnforce2FA).filter(ComnayFeatureEnforce2FA.company_id == company_id).first()
            
        if feature:
            db.delete(feature)
            db.flush()
            
company_feature_enforce_2fa = CRUDCompanyFeatureEnforce2FA(ComnayFeatureEnforce2FA)
