from typing import Optional, List

from sqlalchemy.orm import Session, joinedload, noload

from app.constant.enum import StatusId
from app.crud.base import CRUDBase
from app.models.assistant_log_cross_check import AssistantLogCrossCheck
from app.models.sds import Sds
from app.models.user import User
from app.schemas.assistant_log_cross_check import (
    AssistantLogCrossCheckBase,
    AssistantLogCrossCheckCreate,
    AssistantLogCrossCheckUpdate,
)


class CRUDAssistantLogCrossCheck(
    CRUDBase[
        AssistantLogCrossCheck, AssistantLogCrossCheckBase, AssistantLogCrossCheckCreate
    ]
):
    def get_by_id(self, db: Session, *, id: int) -> Optional[AssistantLogCrossCheck]:
        data = (
            db.query(AssistantLogCrossCheck)
            .filter(AssistantLogCrossCheck.id == id)
            .filter(AssistantLogCrossCheck.deleted_at.is_(None))  # noqa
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
    ) -> List[AssistantLogCrossCheck]:
        subquery = (
            db.query(AssistantLogCrossCheck)
            .filter(Sds.status_id.in_(status_id_list))
            .join(Sds)
            .join(User)
            .options(joinedload(AssistantLogCrossCheck.sds))
            .options(noload(AssistantLogCrossCheck.sds, Sds.assistant_logs))
            .options(noload(AssistantLogCrossCheck.sds, Sds.sds_products))
            .options(noload(AssistantLogCrossCheck.sds, Sds.sds_section2_label))
            .options(noload(AssistantLogCrossCheck.sds, Sds.sds_section2_ghs))
            .options(
                noload(
                    AssistantLogCrossCheck.sds,
                    Sds.sds_section2_ghs_reproductive_toxicities,
                )
            )
            .options(
                noload(
                    AssistantLogCrossCheck.sds,
                    Sds.sds_section2_ghs_toxicity_repeated_exposures,
                )
            )
            .options(
                noload(
                    AssistantLogCrossCheck.sds,
                    Sds.sds_section2_ghs_toxicity_single_exposures,
                )
            )
            .options(noload(AssistantLogCrossCheck.sds, Sds.sds_section3_list))
            .options(noload(AssistantLogCrossCheck.sds, Sds.sds_section9_list))
            .options(noload(AssistantLogCrossCheck.sds, Sds.sds_section14))
            .options(joinedload(AssistantLogCrossCheck.user))
            .filter(AssistantLogCrossCheck.user_id == user_id)
            .filter(AssistantLogCrossCheck.deleted_at.is_(None))  # noqa
        )
        if show_deleted_sds is False:
            subquery = subquery.filter(Sds.deleted_at.is_(None))  # noqa
        return (
            subquery.order_by(
                AssistantLogCrossCheck.created_at.asc(), AssistantLogCrossCheck.id.asc()
            )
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
            db.query(AssistantLogCrossCheck)
            .filter(Sds.status_id.in_(status_id_list))
            .join(Sds)
            .options(joinedload(AssistantLogCrossCheck.sds))
            .options(noload(AssistantLogCrossCheck.sds, Sds.assistant_logs))
            .options(noload(AssistantLogCrossCheck.sds, Sds.sds_products))
            .options(noload(AssistantLogCrossCheck.sds, Sds.sds_section2_label))
            .options(noload(AssistantLogCrossCheck.sds, Sds.sds_section2_ghs))
            .options(
                noload(
                    AssistantLogCrossCheck.sds,
                    Sds.sds_section2_ghs_reproductive_toxicities,
                )
            )
            .options(
                noload(
                    AssistantLogCrossCheck.sds,
                    Sds.sds_section2_ghs_toxicity_repeated_exposures,
                )
            )
            .options(
                noload(
                    AssistantLogCrossCheck.sds,
                    Sds.sds_section2_ghs_toxicity_single_exposures,
                )
            )
            .options(noload(AssistantLogCrossCheck.sds, Sds.sds_section3_list))
            .options(noload(AssistantLogCrossCheck.sds, Sds.sds_section9_list))
            .options(noload(AssistantLogCrossCheck.sds, Sds.sds_section14))
            .filter(AssistantLogCrossCheck.user_id == user_id)
            .filter(AssistantLogCrossCheck.deleted_at.is_(None))  # noqa
        )
        if show_deleted_sds is False:
            subquery = subquery.filter(Sds.deleted_at.is_(None))  # noqa
        return subquery.count()

    def get_by_sds_id(
        self, db: Session, *, sds_id: str
    ) -> List[AssistantLogCrossCheck]:
        return (
            db.query(AssistantLogCrossCheck)
            .filter(AssistantLogCrossCheck.sds_id == sds_id)
            .filter(AssistantLogCrossCheck.deleted_at.is_(None))  # noqa
            .all()
        )

    def create(
        self, db: Session, *, obj_in: AssistantLogCrossCheckCreate
    ) -> AssistantLogCrossCheck:
        db_obj = AssistantLogCrossCheck(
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
        self, db: Session, *, id: int, obj_in: AssistantLogCrossCheckUpdate,
    ) -> AssistantLogCrossCheck:
        assistant_log: Optional[AssistantLogCrossCheck] = (
            db.query(AssistantLogCrossCheck)
            .filter(AssistantLogCrossCheck.id == id)
            .filter(AssistantLogCrossCheck.deleted_at.is_(None))  # noqa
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


assistant_log_cross_check = CRUDAssistantLogCrossCheck(AssistantLogCrossCheck)
