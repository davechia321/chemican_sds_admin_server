from typing import Optional, List

from sqlalchemy.orm import Session, joinedload, noload, subqueryload

from app.constant.enum import StatusId
from app.crud.base import CRUDBase
from app.models.assistant_log import AssistantLog
from app.models.sds import Sds
from app.models.user import User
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
                    User.uuid,
                    User.email,
                    User.last_name,
                    User.first_name,
                    User.middle_name,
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
    ) -> List[AssistantLog]:
        subquery = (
            db.query(AssistantLog)
            .filter(Sds.status_id.in_(status_id_list))
            .join(Sds)
            .join(User)
            .options(joinedload(AssistantLog.sds))
            .options(noload(AssistantLog.sds, Sds.assistant_logs))
            .options(noload(AssistantLog.sds, Sds.sds_products))
            .options(noload(AssistantLog.sds, Sds.sds_section2_label))
            .options(noload(AssistantLog.sds, Sds.sds_section2_ghs))
            .options(
                noload(AssistantLog.sds, Sds.sds_section2_ghs_reproductive_toxicities)
            )
            .options(
                noload(
                    AssistantLog.sds, Sds.sds_section2_ghs_toxicity_repeated_exposures
                )
            )
            .options(
                noload(AssistantLog.sds, Sds.sds_section2_ghs_toxicity_single_exposures)
            )
            .options(noload(AssistantLog.sds, Sds.sds_section3_list))
            .options(noload(AssistantLog.sds, Sds.sds_section9_list))
            .options(noload(AssistantLog.sds, Sds.sds_section14))
            .options(joinedload(AssistantLog.user))
            .filter(AssistantLog.user_id == user_id)
            .filter(AssistantLog.deleted_at.is_(None))  # noqa
        )
        if show_deleted_sds is False:
            subquery = subquery.filter(Sds.deleted_at.is_(None))  # noqa

        return (
            subquery.order_by(AssistantLog.created_at.asc(), AssistantLog.id.asc())
            .offset(offset)
            .limit(limit)
            .all()
        )

    def count_by_user_id(
        self,
        db: Session,
        *,
        user_id: str,
        status_id_list: list[int] = StatusId.to_list(),
        show_deleted_sds: bool = False,
    ) -> int:
        subquery = (
            db.query(AssistantLog)
            .filter(Sds.status_id.in_(status_id_list))
            .join(Sds)
            .options(joinedload(AssistantLog.sds))
            .options(noload(AssistantLog.sds, Sds.assistant_logs))
            .options(noload(AssistantLog.sds, Sds.sds_products))
            .options(noload(AssistantLog.sds, Sds.sds_section2_label))
            .options(noload(AssistantLog.sds, Sds.sds_section2_ghs))
            .options(
                noload(AssistantLog.sds, Sds.sds_section2_ghs_reproductive_toxicities)
            )
            .options(
                noload(
                    AssistantLog.sds, Sds.sds_section2_ghs_toxicity_repeated_exposures
                )
            )
            .options(
                noload(AssistantLog.sds, Sds.sds_section2_ghs_toxicity_single_exposures)
            )
            .options(noload(AssistantLog.sds, Sds.sds_section3_list))
            .options(noload(AssistantLog.sds, Sds.sds_section9_list))
            .options(noload(AssistantLog.sds, Sds.sds_section14))
            .filter(AssistantLog.user_id == user_id)
            .filter(AssistantLog.deleted_at.is_(None))  # noqa
        )
        if show_deleted_sds is False:
            subquery = subquery.filter(Sds.deleted_at.is_(None))  # noqa

        return subquery.count()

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
        db.commit()
        db.refresh(db_obj)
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

        assistant_log.user_id = obj_in.user_id
        assistant_log.sds_id = obj_in.sds_id
        assistant_log.started_at = obj_in.started_at
        assistant_log.ended_at = obj_in.ended_at
        assistant_log.deleted_at = obj_in.deleted_at

        db.commit()
        db.refresh(assistant_log)

        return assistant_log

    def remove(self, db: Session, *, id: int) -> AssistantLog:
        obj = db.query(AssistantLog).get(id)
        db.delete(obj)
        db.commit()
        return obj


assistant_log = CRUDAssistantLog(AssistantLog)
