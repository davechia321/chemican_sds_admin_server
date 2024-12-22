from typing import List

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import CompanyFeatureSwitchSchedule
from app.schemas import CompanyFeatureSwitchScheduleCreate


class CRUDCompanyFeatureSwitchSchedule(CRUDBase[CompanyFeatureSwitchSchedule, CompanyFeatureSwitchScheduleCreate, None]):
    def get_scheduled_by_company_id(
        self,
        db: Session,
        company_id: str,
    ) -> List[CompanyFeatureSwitchSchedule]:
        return (db.query(CompanyFeatureSwitchSchedule)
                .filter(CompanyFeatureSwitchSchedule.company_id == company_id)
                .filter(CompanyFeatureSwitchSchedule.completed_at.is_(None))
                .filter(CompanyFeatureSwitchSchedule.deleted_at.is_(None))
                .order_by(CompanyFeatureSwitchSchedule.scheduled_at.asc())
                .all())

company_feature_switch_schedule = CRUDCompanyFeatureSwitchSchedule(CompanyFeatureSwitchSchedule)
