from datetime import datetime
from typing import List, Optional

from sqlalchemy import and_, or_, bindparam
from sqlalchemy.orm import Session, joinedload

from app.core.security import get_password_hash
from app.crud.base import CRUDBase
from app.models.company import Company
from app.models.company_plan_schedule import CompanyPlanSchedule
from app.models.user import User
from app.schemas.company import CompanyCreate, CompanySummaryResponse, CompanyUpdate
from app.schemas.user import UserCreate


class CRUDCompany(CRUDBase[Company, CompanyCreate, CompanyUpdate]):
    def get_all(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 15,
        search_query: str = None,
    ) -> List[Company]:
        query = db.query(Company)

        if search_query:
            query = query.filter(
                or_(
                    Company.name.ilike(f"%%{search_query}%%"),
                    Company.uuid.ilike(f"%%{search_query}%%"),
                )
            )

        return (
            query
            .filter(Company.deleted_at.is_(None))
            .order_by(Company.created_at.asc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    # 企業一覧ページ用データの取得
    def get_company_summaries(
        self,
        db: Session,
        *,
        searchQuery: str,
        skip: int = 0,
        limit: int = 15,
    ) -> List[CompanySummaryResponse]:
        oldest_users = (
            db.query(
                User.company_id,
                User.first_name.label('first_name'),
                User.last_name.label('last_name'),
                User.email.label('email'),
            )
            .filter(User.deleted_at.is_(None))
            .order_by(
                User.company_id,
                User.created_at.asc()
            )
            .distinct(User.company_id)
            .subquery()
        )

        query = (
            db.query(
                Company.uuid,
                Company.name,
                Company.plan_id,
                Company.subscribed_at,
                Company.renewed_at,
                Company.created_at,
                CompanyPlanSchedule.scheduled_at,
                CompanyPlanSchedule.next_plan_id,
                oldest_users.c.first_name,
                oldest_users.c.last_name,
                oldest_users.c.email,
            )
            .outerjoin(
                CompanyPlanSchedule,
                and_(
                    CompanyPlanSchedule.company_id == Company.uuid,
                    CompanyPlanSchedule.deleted_at.is_(None),
                ),
            )
            .outerjoin(
                oldest_users,
                oldest_users.c.company_id == Company.uuid,
            )
            .filter(Company.deleted_at.is_(None))
        )

        if searchQuery is not None and len(searchQuery) > 0:
            query = query.filter(
                or_(
                    Company.name.ilike(f"%%{searchQuery}%%"),
                    Company.uuid.ilike(f"%%{searchQuery}%%"),
                )
            )
        results = query.order_by(Company.created_at.asc()).offset(skip).limit(limit).all()

        formatted_results = []
        for result in results:
            contact_name = None
            if result.first_name or result.last_name:
                name_parts = []
                if result.last_name:
                    name_parts.append(result.last_name)
                if result.first_name:
                    name_parts.append(result.first_name)
                contact_name = " ".join(name_parts)

            formatted_results.append({
                "uuid": result.uuid,
                "name": result.name,
                "plan_id": result.plan_id,
                "subscribed_at": result.subscribed_at,
                "renewed_at": result.renewed_at,
                "created_at": result.created_at,
                "scheduled_at": result.scheduled_at,
                "next_plan_id": result.next_plan_id,
                "contact_name": contact_name,
                "contact_email": result.email,
            })

        return formatted_results

    def count_company_summaries(self, db: Session, searchQuery: str) -> int:
        query = db.query(Company).filter(Company.deleted_at.is_(None))
        if searchQuery is not None and len(searchQuery) > 0:
            query = query.filter(
                or_(
                    Company.name.ilike(f"%%{searchQuery}%%"),
                    Company.uuid.ilike(f"%%{searchQuery}%%"),
                )
            )
        return query.count()

    def count(self, db: Session) -> int:
        return db.query(Company).filter(Company.deleted_at.is_(None)).count()

    def get_by_uuid(self, db: Session, *, uuid: str) -> Optional[Company]:
        return (
            db.query(Company)
            .filter(Company.uuid == uuid)
            .filter(Company.deleted_at.is_(None))
            .first()
        )

    def get_company_users(self, db: Session, *, company_id: str) -> List[User]:
        return (
            db.query(User)
            .options(joinedload(User.role).joinedload("permissions"))
            .filter(User.company_id == company_id)
            .filter(User.deleted_at.is_(None))
            .all()
        )

    def get_by_customer_id(
        self,
        db: Session,
        *,
        customer_id: str,
    ) -> Optional[Company]:
        return (
            db.query(Company)
            .filter(Company.customer_id == customer_id)
            .filter(Company.deleted_at.is_(None))
            .first()
        )

    def get_with_schedule(self, db: Session, *, uuid: str) -> Optional[Company]:
        return (
            db.query(Company)
            .outerjoin(
                CompanyPlanSchedule,
                and_(
                    CompanyPlanSchedule.company_id == Company.uuid,
                    CompanyPlanSchedule.deleted_at.is_(None),
                ),
            )
            .filter(Company.uuid == uuid)
            .filter(Company.deleted_at.is_(None))
            .first()
        )

    def get_company_detail(self, db: Session, *, uuid: str) -> Optional[Company]:
        return (
            db.query(Company)
            .options(
                joinedload(Company.company_active_features),
            )
            .filter(Company.uuid == uuid)
            .filter(Company.deleted_at.is_(None))
            .first()
        )

    def get_all_before_scheduled_at(
        self, db: Session, *, scheduled_at: datetime
    ) -> List[Company]:
        return (
            db.query(Company)
            .join(
                CompanyPlanSchedule,
                and_(
                    CompanyPlanSchedule.company_id == Company.uuid,
                    CompanyPlanSchedule.deleted_at.is_(None),
                ),
            )
            .filter(CompanyPlanSchedule.scheduled_at <= scheduled_at)
            .filter(Company.deleted_at.is_(None))
            .all()
        )

    def create(self, db: Session, *, obj_in: CompanyCreate) -> Company:
        db_obj = Company(
            uuid=obj_in.uuid,
            name=obj_in.name,
            phone=obj_in.phone,
            customer_id=obj_in.customer_id,
            subscription_id=obj_in.subscription_id,
            plan_id=obj_in.plan_id,
            next_paid_at=obj_in.next_paid_at,
            renewed_at=obj_in.renewed_at,
            subscribed_at=obj_in.subscribed_at,
            deleted_at=obj_in.deleted_at,
        )
        db.add(db_obj)
        db.flush()
        return db_obj

    def create_with_user(
        self, db: Session, *, obj_in_company: CompanyCreate, obj_in_user: UserCreate
    ) -> Company:
        db_obj_company = Company(
            uuid=obj_in_company.uuid,
            name=obj_in_company.name,
            phone=obj_in_company.phone,
            customer_id=obj_in_company.customer_id,
            subscription_id=obj_in_company.subscription_id,
            next_paid_at=obj_in_company.next_paid_at,
            plan_id=obj_in_company.plan_id,
            renewed_at=obj_in_company.renewed_at,
            subscribed_at=obj_in_company.subscribed_at,
            deleted_at=obj_in_company.deleted_at,
        )
        db_obj_user = User(
            uuid=obj_in_user.uuid,
            first_name=obj_in_user.first_name,
            last_name=obj_in_user.last_name,
            middle_name=obj_in_user.middle_name,
            email=obj_in_user.email,
            company_id=obj_in_company.uuid,
            position=obj_in_user.position,
            phone=obj_in_user.phone,
            role_id=obj_in_user.role_id,
            hashed_password=get_password_hash(obj_in_user.password),
            is_active=obj_in_user.is_active,
        )
        db_obj_company.users = [db_obj_user]
        db.add(db_obj_company)
        db.flush()

        return db_obj_company

    def update(
        self,
        db: Session,
        *,
        db_obj: Company,
        obj_in: CompanyUpdate,
    ) -> Company:
        company = self.get_by_uuid(db, uuid=db_obj.uuid)

        if company is None:
            raise Exception

        db_schedule = company.company_plan_schedules
        if obj_in.company_plan_schedule is not None:
            db_schedule.append(CompanyPlanSchedule(
                company_id=obj_in.company_plan_schedule.company_id,
                next_plan_id=obj_in.company_plan_schedule.next_plan_id,
                scheduled_at=obj_in.company_plan_schedule.scheduled_at,
                migrate_sds=obj_in.company_plan_schedule.migrate_sds,
                migrate_user=obj_in.company_plan_schedule.migrate_user,
                convert_company_uuids=obj_in.company_plan_schedule.convert_company_uuids,
            ))

        company.uuid = obj_in.uuid
        company.name = obj_in.name
        company.phone = obj_in.phone
        company.customer_id = obj_in.customer_id
        company.subscription_id = obj_in.subscription_id
        company.next_paid_at = obj_in.next_paid_at
        company.plan_id = obj_in.plan_id
        company.attachment_limit_id = obj_in.attachment_limit_id
        company.subscribed_at = obj_in.subscribed_at
        company.renewed_at = obj_in.renewed_at
        company.deleted_at = obj_in.deleted_at
        company.company_plan_schedules = db_schedule

        db.flush()

        return company

    def scheduled_plan_change(
        self, db: Session, *, uuid: str, plan_id: int, deleted_at: datetime
    ) -> Company:
        company = (
            db.query(Company)
            .filter(Company.uuid == uuid)
            .filter(Company.deleted_at.is_(None))
            .first()
        )
        if company is None:
            raise Exception

        company.plan_id = plan_id
        for schedule in company.company_plan_schedules:
            schedule.deleted_at = deleted_at

        db.flush()

        return company

    def delete(self, db: Session, *, uuid: str, deleted_at: datetime) -> Company:
        company = (
            db.query(Company)
            .filter(Company.uuid == uuid)
            .filter(Company.deleted_at.is_(None))
            .first()
        )
        if company is None:
            raise Exception

        company.deleted_at = deleted_at
        for schedule in company.company_plan_schedules:
            schedule.deleted_at = deleted_at

        db.flush()

        return company


company = CRUDCompany(Company)
