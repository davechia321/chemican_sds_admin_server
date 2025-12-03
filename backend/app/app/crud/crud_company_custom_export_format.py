from datetime import datetime
from typing import Any, List, Optional

from sqlalchemy import asc, desc
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.company_custom_export_format import CompanyCustomExportFormat
from app.models.company import Company
from app.schemas.custom_export_format import CustomExportFormatCreate


class CRUDCompanyCustomExportFormat(CRUDBase[CompanyCustomExportFormat, None, None]):
    def get_by_id(
        self, db: Session, *, custom_export_format_id: int, include_deleted: bool = False
    ) -> Optional[CompanyCustomExportFormat]:
        query = db.query(self.model).filter(self.model.id == custom_export_format_id)
        if not include_deleted:
            query = query.filter(CompanyCustomExportFormat.deleted_at.is_(None))
        return query.first()

    def get_by_company_id_and_custom_format_key(
        self,
        db: Session,
        *,
        company_id: str,
        custom_format_key: str,
        include_deleted: bool = False,
    ) -> Optional[CompanyCustomExportFormat]:
        query = (
            db.query(self.model)
            .filter(CompanyCustomExportFormat.company_id == company_id)
            .filter(CompanyCustomExportFormat.custom_format_key == custom_format_key)
        )
        if not include_deleted:
            query = query.filter(CompanyCustomExportFormat.deleted_at.is_(None))
        return query.first()

    def get_by_company_id(
        self, db: Session, *, company_id: str
    ) -> List[CompanyCustomExportFormat]:
        return (
            db.query(self.model)
            .filter(CompanyCustomExportFormat.company_id == company_id)
            .filter(CompanyCustomExportFormat.deleted_at.is_(None))
            .all()
        )

    def get_by_export_format(
        self, db: Session, *, company_id: str, export_format: str
    ) -> Optional[CompanyCustomExportFormat]:
        return (
            db.query(self.model)
            .filter(CompanyCustomExportFormat.company_id == company_id)
            .filter(CompanyCustomExportFormat.export_format == export_format)
            .filter(CompanyCustomExportFormat.deleted_at.is_(None))
            .first()
        )

    def find_custom_queries(
        self, db: Session, *, company_id: str
    ) -> List[CompanyCustomExportFormat]:
        return (
            db.query(self.model)
            .filter(CompanyCustomExportFormat.company_id == company_id)
            .filter(CompanyCustomExportFormat.deleted_at.is_(None))
            .all()
        )

    def create_with_validation(
        self,
        db: Session,
        *,
        obj_in: CustomExportFormatCreate,
    ) -> CompanyCustomExportFormat:
        db_obj = CompanyCustomExportFormat(
            company_id=obj_in.company_id,
            file_format=obj_in.file_format,
            export_format=obj_in.export_format,
            sort=obj_in.sort,
            custom_format_key=obj_in.custom_format_key,
            deleted_at=None,
        )
        db.add(db_obj)
        db.flush()
        db.refresh(db_obj)
        return db_obj

    def soft_delete(
        self,
        db: Session,
        *,
        db_obj: CompanyCustomExportFormat,
    ) -> CompanyCustomExportFormat:
        db_obj.deleted_at = datetime.utcnow()
        db.add(db_obj)
        db.flush()
        db.refresh(db_obj)
        return db_obj

    def restore_from_soft_delete(
        self,
        db: Session,
        *,
        db_obj: CompanyCustomExportFormat,
        obj_in: CustomExportFormatCreate,
    ) -> CompanyCustomExportFormat:
        db_obj.file_format = obj_in.file_format
        db_obj.export_format = obj_in.export_format
        db_obj.sort = obj_in.sort
        db_obj.custom_format_key = obj_in.custom_format_key
        db_obj.deleted_at = None
        db.add(db_obj)
        db.flush()
        db.refresh(db_obj)
        return db_obj

    def get_all_with_company_name(
        self,
        db: Session,
        *,
        page: int = 1,
        per_page: int = 25,
        sort_field: str = "sort",
        sort_order: str = "asc",
        search: Optional[str] = None,
    ) -> Any:
        """企業名を含む全てのカスタムエクスポート形式を取得する"""
        query = db.query(
            CompanyCustomExportFormat.company_id,
            CompanyCustomExportFormat.export_format,
            CompanyCustomExportFormat.sort,
            CompanyCustomExportFormat.custom_format_key,
            Company.name.label('company_name')
        ).join(
            Company,
            CompanyCustomExportFormat.company_id == Company.uuid
        ).filter(CompanyCustomExportFormat.deleted_at.is_(None))

        # 検索フィルタ
        if search:
            query = query.filter(Company.name.ilike(f"%{search}%"))

        # ソート
        if sort_field == "company_name":
            if sort_order.lower() == "desc":
                query = query.order_by(desc(Company.name))
            else:
                query = query.order_by(asc(Company.name))
        else:
            sort_attr = getattr(CompanyCustomExportFormat, sort_field, None)
            if sort_attr:
                if sort_order.lower() == "desc":
                    query = query.order_by(desc(sort_attr))
                else:
                    query = query.order_by(asc(sort_attr))

        # 総件数取得
        total = query.count()

        # ページネーション
        offset = (page - 1) * per_page
        results = query.offset(offset).limit(per_page).all()

        # レスポンス用データに変換
        data = []
        for result in results:
            data.append({
                "id": f"{result.company_id}_{result.custom_format_key}",  # 一意なIDを生成
                "company_id": result.company_id,
                "company_name": result.company_name,
                "export_format": result.export_format,
                "sort": result.sort,
                "custom_format_key": result.custom_format_key,
            })

        return {"data": data, "total": total}


company_custom_export_format = CRUDCompanyCustomExportFormat(CompanyCustomExportFormat)
