from datetime import datetime
from typing import List, Optional, Union

from sqlalchemy.orm import Session, joinedload, noload, subqueryload

from app.constant.enum import StatusId
from app.crud.base import CRUDBase
from app.models.assistant_log import AssistantLog
from app.models.assistant_log_reanalysis import AssistantLogReanalysis
from app.models.sds import Sds
from app.models.admin_user import AdminUser
from app.schemas.assistant_log import (
    AssistantLogBase,
    AssistantLogCreate,
    AssistantLogUpdate,
)


class CRUDAssistantLog(CRUDBase[AssistantLog, AssistantLogBase, AssistantLogCreate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[AssistantLog]:
        data = (
            db.query(AssistantLog)
            .filter(AssistantLog.id == id)
            .filter(AssistantLog.deleted_at.is_(None))  # noqa
            .options(
                subqueryload(AssistantLog.user).load_only(
                    AdminUser.uuid,
                    AdminUser.email,
                    AdminUser.last_name,
                    AdminUser.first_name,
                    AdminUser.middle_name,
                )
            )
            .first()
        )
        return data

    def get_by_user_id(
        self,
        db: Session,
        *,
        user_id: str,
        offset: int = 0,
        limit: int = 50,
        status_id_list: list[int] = StatusId.to_list(),
        show_deleted_sds: bool = False,
    ) -> List[Union[AssistantLog, AssistantLogReanalysis]]:
        results = []
        
        # Get regular assistant logs (exclude reanalysis statuses)
        regular_status_list = [s for s in status_id_list if s not in [StatusId.REANALYSIS_REQUEST, StatusId.REANALYSIS_PROCESSING]]
        if regular_status_list:
            subquery = (
                db.query(AssistantLog)
                .filter(Sds.status_id.in_(regular_status_list))
                .join(Sds, Sds.uuid == AssistantLog.sds_id)
                .join(AdminUser, AdminUser.uuid == AssistantLog.user_id)
                .options(joinedload(AssistantLog.sds))
                .options(noload(AssistantLog.sds, Sds.assistant_logs))
                .options(noload(AssistantLog.sds, Sds.sds_products))
                .options(noload(AssistantLog.sds, Sds.sds_section14))
                .options(joinedload(AssistantLog.user))
                .filter(AssistantLog.user_id == user_id)
                .filter(AssistantLog.deleted_at.is_(None))  # noqa
            )
            if show_deleted_sds is False:
                subquery = subquery.filter(Sds.deleted_at.is_(None))  # noqa
            
            results.extend(subquery.all())
        
        # Get reanalysis logs if reanalysis statuses are requested
        reanalysis_status_list = [s for s in status_id_list if s in [StatusId.REANALYSIS_REQUEST, StatusId.REANALYSIS_PROCESSING]]
        if reanalysis_status_list:
            reanalysis_query = (
                db.query(AssistantLogReanalysis)
                .filter(Sds.status_id.in_(reanalysis_status_list))
                .join(Sds, Sds.uuid == AssistantLogReanalysis.sds_id)
                .join(AdminUser, AdminUser.uuid == AssistantLogReanalysis.user_id)
                .options(joinedload(AssistantLogReanalysis.sds))
                .options(noload(AssistantLogReanalysis.sds, Sds.assistant_logs))
                .options(noload(AssistantLogReanalysis.sds, Sds.sds_products))
                .options(noload(AssistantLogReanalysis.sds, Sds.sds_section14))
                .options(joinedload(AssistantLogReanalysis.user))
                .filter(AssistantLogReanalysis.user_id == user_id)
                .filter(AssistantLogReanalysis.deleted_at.is_(None))  # noqa
            )
            if show_deleted_sds is False:
                reanalysis_query = reanalysis_query.filter(Sds.deleted_at.is_(None))  # noqa
            
            results.extend(reanalysis_query.all())
        
        # Sort by created_at
        results.sort(key=lambda x: (x.created_at, x.id))
        
        # Apply pagination
        return results[offset:offset + limit]

    def count_by_user_id(
        self,
        db: Session,
        *,
        user_id: str,
        status_id_list: list[int] = StatusId.to_list(),
        show_deleted_sds: bool = False,
    ) -> int:
        count = 0
        
        # Count regular assistant logs (exclude reanalysis statuses)
        regular_status_list = [s for s in status_id_list if s not in [StatusId.REANALYSIS_REQUEST, StatusId.REANALYSIS_PROCESSING]]
        if regular_status_list:
            subquery = (
                db.query(AssistantLog)
                .filter(Sds.status_id.in_(regular_status_list))
                .join(Sds)
                .options(joinedload(AssistantLog.sds))
                .options(noload(AssistantLog.sds, Sds.assistant_logs))
                .options(noload(AssistantLog.sds, Sds.sds_products))
                .options(noload(AssistantLog.sds, Sds.sds_section14))
                .filter(AssistantLog.user_id == user_id)
                .filter(AssistantLog.deleted_at.is_(None))  # noqa
            )
            if show_deleted_sds is False:
                subquery = subquery.filter(Sds.deleted_at.is_(None))  # noqa
            
            count += subquery.count()
        
        # Count reanalysis logs if reanalysis statuses are requested
        reanalysis_status_list = [s for s in status_id_list if s in [StatusId.REANALYSIS_REQUEST, StatusId.REANALYSIS_PROCESSING]]
        if reanalysis_status_list:
            reanalysis_query = (
                db.query(AssistantLogReanalysis)
                .filter(Sds.status_id.in_(reanalysis_status_list))
                .join(Sds)
                .options(joinedload(AssistantLogReanalysis.sds))
                .options(noload(AssistantLogReanalysis.sds, Sds.assistant_logs))
                .options(noload(AssistantLogReanalysis.sds, Sds.sds_products))
                .options(noload(AssistantLogReanalysis.sds, Sds.sds_section14))
                .filter(AssistantLogReanalysis.user_id == user_id)
                .filter(AssistantLogReanalysis.deleted_at.is_(None))  # noqa
            )
            if show_deleted_sds is False:
                reanalysis_query = reanalysis_query.filter(Sds.deleted_at.is_(None))  # noqa
            
            count += reanalysis_query.count()
        
        return count

    def get_by_sds_id(self, db: Session, *, sds_id: str) -> List[AssistantLog]:
        return (
            db.query(AssistantLog)
            .filter(AssistantLog.sds_id == sds_id)
            .filter(AssistantLog.deleted_at.is_(None))  # noqa
            .all()
        )

    def create(self, db: Session, *, obj_in: AssistantLogCreate) -> AssistantLog:
        db_obj = AssistantLog(
            user_id=obj_in.user_id,
            sds_id=obj_in.sds_id,
            started_at=obj_in.started_at,
            ended_at=obj_in.ended_at,
            deleted_at=obj_in.deleted_at,
        )
        db.add(db_obj)
        db.flush()
        return db_obj

    def update(
        self, db: Session, *, id: int, obj_in: AssistantLogUpdate,
    ) -> AssistantLog:
        assistant_log: Optional[AssistantLog] = (
            db.query(AssistantLog)
            .filter(AssistantLog.id == id)
            .filter(AssistantLog.deleted_at.is_(None))  # noqa
            .first()
        )
        if assistant_log is None:
            raise Exception

        assistant_log.started_at = obj_in.started_at
        assistant_log.ended_at = obj_in.ended_at
        assistant_log.deleted_at = obj_in.deleted_at

        db.flush()

        return assistant_log

    def delete(self, db: Session, *, id: int) -> AssistantLog:
        obj = db.query(AssistantLog).filter(AssistantLog.id == id).first()
        obj.deleted_at = datetime.now()
        db.flush()

        return obj


assistant_log = CRUDAssistantLog(AssistantLog)
