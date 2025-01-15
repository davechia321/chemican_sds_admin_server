from datetime import datetime
from typing import List

from sqlalchemy.orm import Session, joinedload

from app.crud.base import CRUDBase
from app.models import CompanyFeatureSwitchSchedule
from app.schemas import CompanyFeatureSwitchScheduleCreate

class CRUDCompanyFeatureSwitchSchedule(CRUDBase[CompanyFeatureSwitchSchedule, CompanyFeatureSwitchScheduleCreate, None]):
    def get_by_id_and_company_id(self, db: Session, id: int, company_id: str) -> CompanyFeatureSwitchSchedule:
        return (db.query(CompanyFeatureSwitchSchedule)
                .filter(CompanyFeatureSwitchSchedule.id == id)
                .filter(CompanyFeatureSwitchSchedule.company_id == company_id)
                .first())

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

    def get_all_before_scheduled_at(self, db: Session, scheduled_at: datetime) -> List[CompanyFeatureSwitchSchedule]:
        return (db.query(CompanyFeatureSwitchSchedule)
                .options(joinedload(CompanyFeatureSwitchSchedule.company).joinedload('company_active_features'))
                .filter(CompanyFeatureSwitchSchedule.scheduled_at <= scheduled_at)
                .filter(CompanyFeatureSwitchSchedule.completed_at.is_(None))
                .filter(CompanyFeatureSwitchSchedule.deleted_at.is_(None))
                .order_by(CompanyFeatureSwitchSchedule.scheduled_at.asc())
                .all())

    def update_completed_at(
        self,
        db: Session,
        id: int,
        company_id: str,
        completed_at: datetime,
    ):
        schedule = self.get_by_id_and_company_id(db, id=id, company_id=company_id)
        if schedule is None:
            raise Exception

        schedule.completed_at = completed_at
        db.flush()
        return schedule

    def delete(self, db: Session, schedule_id: int, company_id: str) -> CompanyFeatureSwitchSchedule:
        schedule = self.get_by_id_and_company_id(db, id=schedule_id, company_id=company_id)
        if schedule is None:
            raise Exception
        schedule.deleted_at = datetime.now()
        db.flush()
        return schedule


company_feature_switch_schedule = CRUDCompanyFeatureSwitchSchedule(CompanyFeatureSwitchSchedule)
