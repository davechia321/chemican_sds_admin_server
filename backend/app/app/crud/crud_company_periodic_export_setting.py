from datetime import datetime
from sqlalchemy import or_
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.company_periodic_export_setting import CompanyPeriodicExportSetting
from app.schemas.company_periodic_export_setting import (
    CompanyPeriodicExportSettingBase,
    CompanyPeriodicExportSettingCreate,
)


class CRUDCompanyPeriodicExportSetting(
    CRUDBase[
        CompanyPeriodicExportSetting,
        CompanyPeriodicExportSettingBase,
        CompanyPeriodicExportSettingCreate,
    ]
):
    def delete_all_by_company_id(self, db: Session, *, company_id: str):
        """企業に紐づく定期エクスポート設定を削除する"""
        db.execute(
            CompanyPeriodicExportSetting.__table__.update()
            .where(
                CompanyPeriodicExportSetting.company_id == company_id,
                CompanyPeriodicExportSetting.deleted_at.is_(None),
            )
            .values(deleted_at=datetime.now())
        )
        db.flush()

    def disable_all_by_company_id(self, db: Session, *, company_id: str):
        """企業に紐づく定期エクスポート設定をすべて無効にする"""
        db.execute(
            CompanyPeriodicExportSetting.__table__.update()
            .where(
                CompanyPeriodicExportSetting.company_id == company_id,
                CompanyPeriodicExportSetting.deleted_at.is_(None),
            )
            .values(next_execute_at=None)
        )
        db.flush()

    def disable_all_related_user_id(self, db: Session, *, user_id: str):
        """ユーザーが含まれる定期エクスポート設定をすべて無効にする"""
        db.execute(
            CompanyPeriodicExportSetting.__table__.update()
            .where(
                or_(
                    CompanyPeriodicExportSetting.user_id == user_id,
                    CompanyPeriodicExportSetting.cc_user_ids.like(f"%{user_id}%"),
                ),
                CompanyPeriodicExportSetting.deleted_at.is_(None),
            )
            .values(next_execute_at=None)
        )
        db.flush()


company_periodic_export_setting = CRUDCompanyPeriodicExportSetting(
    CompanyPeriodicExportSetting
)
