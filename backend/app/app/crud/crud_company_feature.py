from typing import List

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import MCompanyFeature
from app.models.company import Company


class CRUDCompanyFeature(CRUDBase[MCompanyFeature, None, None]):
    def get_all(
        self,
        db: Session,
    ) -> List[Company]:
        return db.query(MCompanyFeature).all()

company_feature = CRUDCompanyFeature(MCompanyFeature)
