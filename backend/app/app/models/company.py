from datetime import datetime
from typing import List
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Session, relationship
from sqlalchemy.ext.declarative import declared_attr

from app import crud, models, schemas
from app.core.config import settings
from app.constant.enum import PlanId
from app.models.base_model import BaseModel
from google.cloud import storage


class Company(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "company"

    deleted_at = Column(DateTime, default=None, nullable=True)
    uuid = Column(String, primary_key=True, index=True)
    name = Column(String, index=True)
    phone = Column(String, default=None)
    customer_id = Column(String, index=True)
    next_paid_at = Column(DateTime)
    renewed_at = Column(DateTime, default=None)
    subscribed_at = Column(DateTime, default=None)
    plan_id = Column(
        "plan_id", Integer, ForeignKey("m_plan.id"), default=f"{PlanId.FREE}"
    )
    subscription_id = Column("subscription_id", String, default="")
    users = relationship("User", back_populates="company")
    sdses = relationship("Sds", back_populates="company")
    whitelist_ips = relationship("WhitelistIp", back_populates="company")
    companyPlanSchedules = relationship("CompanyPlanSchedule", back_populates="company")


def convert_companies(
    db: Session,
    migrate_sds: bool,
    migrate_user: bool,
    from_uuids: List[str],
    to_uuid: str,
):
    # storage_client = storage.Client()
    # bucket = storage_client.bucket(settings.GOOGLE_STORAGE_BUCKET)

    deleted_at = datetime.now()
    for from_uuid in from_uuids:
        if migrate_sds:
            # sdsの企業IDを変更
            crud.sds.change_company(db, from_uuid, to_uuid)
            # TODO: 上のsds IDに相当するGCのストレージを移動 非同期で投げっぱなし（エラー時はSlack通知

            # 移行済み企業を削除
            crud.company.delete(db, uuid=from_uuid, deleted_at=deleted_at)
            crud.sds.delete_company_sdses(
                db, company_id=from_uuid, deleted_at=deleted_at
            )
            crud.department.delete_company_departments(db, company_id=from_uuid)
        if migrate_user:
            crud.user.change_company(db, from_uuid, to_uuid)
        if migrate_sds or migrate_user:
            crud.user.delete_company_users(
                db, company_id=from_uuid, deleted_at=deleted_at
            )
