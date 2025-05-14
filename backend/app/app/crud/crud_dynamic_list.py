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
