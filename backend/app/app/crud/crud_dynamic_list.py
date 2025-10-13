from datetime import datetime
from typing import Optional, List

from app.crud.base import CRUDBase
from app.models.dynamic_list import DynamicList
from app.schemas.dynamic_list import DynamicListCreate, DynamicListUpdate
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import or_


class CRUDDynamicList(CRUDBase[DynamicList, DynamicListCreate, DynamicListUpdate]):  # noqa E501
    def create(self, db: Session, *, obj_in: DynamicListCreate) -> DynamicList:
        db_obj = DynamicList(
            company_id=obj_in.company_id,
            name=obj_in.name,
            description=obj_in.description,
            query=obj_in.query,
            is_query_ready=obj_in.is_query_ready,
            highlight=obj_in.highlight,
            created_by=obj_in.created_by,
            last_count=obj_in.last_count,
        )
        db.add(db_obj)
        db.flush()

        return db_obj

    def get_by_id(self, db: Session, *, id: int) -> Optional[DynamicList]:
        data = (
            db.query(DynamicList)
            .filter(DynamicList.id == id)
            .filter(DynamicList.deleted_at.is_(None))  # noqa
            .first()
        )
        return data

    def get_multi(
        self,
        db: Session,
        *,
        company_id: Optional[str] = None,
        keywords: Optional[List[str]] = None,
        dynamic_list_id: Optional[int] = None,
        law_id: Optional[int] = None,
        regulation_id: Optional[int] = None,
        sort_field: Optional[str] = None,
        sort_order: Optional[str] = "asc",
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> list[DynamicList]:  # noqa E501
        query = db.query(DynamicList).filter(DynamicList.deleted_at.is_(None)).options(joinedload(DynamicList.company))  # noqa

        if company_id:
            query = query.filter(DynamicList.company_id == company_id)

        if keywords:
            search_conditions = []
            for keyword in keywords:
                if keyword:
                    search_conditions.append(DynamicList.name.ilike(f"%{keyword}%"))
                    search_conditions.append(DynamicList.description.ilike(f"%{keyword}%"))
            if search_conditions:
                query = query.filter(or_(*search_conditions))

        if dynamic_list_id is not None:
            query = query.filter(DynamicList.id == dynamic_list_id)

        if law_id is not None:
            query = query.filter(DynamicList.law_ids.op('@>')([law_id]))

        if regulation_id is not None:
            query = query.filter(DynamicList.regulation_ids.op('@>')([regulation_id]))

        # ソート処理を追加
        if sort_field:
            if sort_field == "company.name":
                # 企業名でのソート（Companyテーブルのname列）
                from app.models.company import Company
                query = query.join(Company).order_by(
                    Company.name.desc() if sort_order == "desc" else Company.name.asc()
                )
            elif sort_field in ["law_ids", "regulation_ids", "dbt_types"]:
                # 配列型フィールドのソート - 配列を文字列に変換してソート
                from sqlalchemy import func, cast, Text
                sort_column = getattr(DynamicList, sort_field)
                # 配列を文字列に変換してソート（NULL値は空文字列として扱う）
                array_as_text = func.coalesce(cast(sort_column, Text), '')
                if sort_order == "desc":
                    query = query.order_by(array_as_text.desc())
                else:
                    query = query.order_by(array_as_text.asc())
            elif sort_field in ["name", "description", "link", "created_by", "query"]:
                # 文字列型フィールドのソート（NULL値を考慮）
                from sqlalchemy import func
                sort_column = getattr(DynamicList, sort_field)
                # NULL値を空文字列として扱ってソート
                column_with_null_handling = func.coalesce(sort_column, '')
                if sort_order == "desc":
                    query = query.order_by(column_with_null_handling.desc())
                else:
                    query = query.order_by(column_with_null_handling.asc())
            elif hasattr(DynamicList, sort_field):
                # その他のフィールドのソート（日時型など）
                sort_column = getattr(DynamicList, sort_field)
                if sort_order == "desc":
                    query = query.order_by(sort_column.desc())
                else:
                    query = query.order_by(sort_column.asc())
            else:
                # デフォルトソート：作成日時の降順
                query = query.order_by(DynamicList.created_at.desc())
        else:
            # デフォルトソート：作成日時の降順
            query = query.order_by(DynamicList.created_at.desc())

        if skip is not None:
            query = query.offset(skip)
        if limit is not None:
            query = query.limit(limit)

        data = query.all()
        return data

    def get_multi_by_company_id(
        self, db: Session, *, company_id: str, limit: int, skip: int
    ) -> list[DynamicList]:
        data = (
            db.query(DynamicList)
            .filter(DynamicList.company_id == company_id)
            .filter(DynamicList.deleted_at.is_(None))  # noqa
            .options(joinedload(DynamicList.company))
            .offset(skip)
            .limit(limit)
            .all()
        )
        return data

    # 動的リスト（親）は物理削除した方がいいかも
    def delete(self, db: Session, *, id: int) -> Optional[DynamicList]:
        obj = db.query(DynamicList).get(id)
        db.delete(obj)
        db_obj = db.commit()
        return db_obj

    def count(
        self,
        db: Session,
        *,
        company_id: Optional[str] = None,
        keywords: Optional[List[str]] = None,
        dynamic_list_id: Optional[int] = None,
        law_id: Optional[int] = None,
        regulation_id: Optional[int] = None,
    ) -> int:
        query = db.query(DynamicList).filter(DynamicList.deleted_at.is_(None))

        if company_id:
            query = query.filter(DynamicList.company_id == company_id)

        if keywords:
            search_conditions = []
            for keyword in keywords:
                if keyword:
                    search_conditions.append(DynamicList.name.ilike(f"%{keyword}%"))
                    search_conditions.append(DynamicList.description.ilike(f"%{keyword}%"))
            if search_conditions:
                query = query.filter(or_(*search_conditions))

        if dynamic_list_id is not None:
            query = query.filter(DynamicList.id == dynamic_list_id)

        if law_id is not None:
            query = query.filter(DynamicList.law_ids.op('@>')([law_id]))

        if regulation_id is not None:
            query = query.filter(DynamicList.regulation_ids.op('@>')([regulation_id]))

        return query.count()

    def suspend_by_disabling_feature(self, db: Session, *, company_id: str):
        (db.query(DynamicList)
         .filter(DynamicList.company_id == company_id)
         .filter(DynamicList.name.not_in([
            "毒物及び劇物取締法の規制対象物質を含む可能性のあるSDS",
            "安衛法：ラベル表示・SDS交付の義務化対象物質（リスクアセスメント対象物質）を含む可能性のあるSDS",
            "安衛法：皮膚等障害化学物質（労働安全衛生規則第594条の２（令和６年４月１日施行））及び特別規則に基づく不浸透性の保護具等の使用義務物質を含む可能性のあるSDS",
            "安衛法：濃度基準値が設定されている対象物質を含む可能性のあるSDSのリスト（2025年10月施行分を含む）",
            "安衛法：濃度基準値が設定されている対象物質を含む可能性のあるSDSのリスト",
            "安衛法：強い変異原性が認められた化学物質を含む可能性のあるSDS",
            "安衛法：「がん原性物質」及び「がん原性に係る指針対象物質に該当する物質」を含む可能性のあるSDS",
            "化管法対象物質：令和４年度分までの排出量等の把握や令和４年度末までのSDS提供の対象",
            "化管法対象物質：令和５年度分以降の排出量等の把握や令和５年度以降のSDS提供の対象",
            "SDSの最終更新日・改訂日（作成日しか記載がない場合は作成日）から5年以上経過している可能性のあるSDS",
            "REACH規則 SVHC対象物質（第31次まで）を含む可能性のあるSDS",
         ]))
         .update({DynamicList.suspended_at: datetime.now()}, synchronize_session="fetch"))
        db.flush()


dynamic_list = CRUDDynamicList(DynamicList)
