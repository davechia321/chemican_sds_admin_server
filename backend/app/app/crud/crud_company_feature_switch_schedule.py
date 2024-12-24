from datetime import datetime
from typing import List

from sqlalchemy.orm import Session, joinedload

from app.crud.base import CRUDBase
from app.models import CompanyFeatureSwitchSchedule
from app.schemas import CompanyFeatureSwitchScheduleCreate
from app.schemas.company_feature_switch_schedule import CompanyFeatureSwitchScheduleUpdate


class CRUDCompanyFeatureSwitchSchedule(CRUDBase[CompanyFeatureSwitchSchedule, CompanyFeatureSwitchScheduleCreate, None]):
    def get_by_id(self, db: Session, id: int) -> CompanyFeatureSwitchSchedule:
        return (db.query(CompanyFeatureSwitchSchedule)
                .get(id))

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

    def update(
        self,
        db: Session,
        id: int,
        obj_in: CompanyFeatureSwitchScheduleUpdate
    ):
        schedule = self.get_by_id(db, id)
        if schedule is None:
            raise Exception

        if obj_in.deleted_at is not None:
            schedule.deleted_at = obj_in.deleted_at
        if obj_in.completed_at is not None:
            schedule.completed_at = obj_in.completed_at
        db.flush()
        return schedule


company_feature_switch_schedule = CRUDCompanyFeatureSwitchSchedule(CompanyFeatureSwitchSchedule)
