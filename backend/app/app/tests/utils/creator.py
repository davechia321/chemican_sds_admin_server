import copy
import uuid
from datetime import datetime
from typing import List, Optional

from sqlalchemy.orm import Session

from app import crud
from app.constant.enum import PlanId
from app.models import Company, CompanyActiveFeature, CompanyFeatureSwitchSchedule, CompanyFeatureEnforce2FA
from app.schemas import CompanyCreate, CompanyFeatureSwitchScheduleCreate
from app.tests.utils.utils import random_lower_string


def create_company_v2(
    db: Session,
    company_id: Optional[str] = None,
    name: Optional[str] = None,
    phone: Optional[str] = None,
    customer_id: Optional[str] = None,
    subscription_id: Optional[str] = None,
    plan_id: Optional[int] = PlanId.FREE.value,
    next_paid_at: Optional[str] = None,
    renewed_at: Optional[str] = None,
    subscribed_at: Optional[str] = None,
    active_features: Optional[List[str]] = []
) -> Company:
    company = crud.company.create(db=db, obj_in=CompanyCreate(
        uuid=company_id if company_id is not None else str(uuid.uuid4()),
        name=name if name is not None else random_lower_string(),
        phone=phone if phone is not None else random_lower_string(),
        customer_id=customer_id if customer_id is not None else random_lower_string(),
        subscription_id=subscription_id if subscription_id is not None else random_lower_string(),
        plan_id=plan_id,
        next_paid_at=next_paid_at,
        renewed_at=renewed_at,
        subscribed_at=subscribed_at,
    ))
    if active_features:
        list_db_in = [CompanyActiveFeature(
            company_id=company.uuid,
            company_feature_id=feature,
        ) for feature in active_features]
        db.add_all(list_db_in)

    db.commit()
    return copy.deepcopy(crud.company.get(db, uuid=company.uuid))

def configure_enforce_2fa(
    db: Session,
    company: Company,
) -> None:
    enforce2fa = CompanyFeatureEnforce2FA(
        company_id=company.uuid,
        enabled=True,
    )
    
    db.add(enforce2fa)
    db.commit()
    return

def create_company_feature_switch_schedule(
    db: Session,
    company_id: str,
    next_active_feature_ids: Optional[str] = None,
    scheduled_at: Optional[str] = None,
) -> CompanyFeatureSwitchSchedule:
    schedule = crud.company_feature_switch_schedule.create(db=db, obj_in=CompanyFeatureSwitchScheduleCreate(
        company_id=company_id,
        next_active_feature_ids=next_active_feature_ids if next_active_feature_ids is not None else "",
        scheduled_at=scheduled_at if scheduled_at is not None else datetime.now(),
    ))
    db.commit()
    return copy.deepcopy(crud.company_feature_switch_schedule.get_by_id_and_company_id(db, id=schedule.id, company_id=company_id))
