from datetime import datetime
from typing import List, Optional

from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models import BlockedUser, User
from app.schemas import BlockedUserCreate, BlockedUserUpdate


class CRUDBlockedUser(CRUDBase[BlockedUser, BlockedUserCreate, BlockedUserUpdate]):
    def create_or_update_bulk(
        self,
        db:Session,
        *,
        company_users: List[User],
        block_type: int,
        reason: str,
        expired_at: Optional[datetime] = None
    ):
        insert_list = []
        update_list = []
        for user in company_users:
            if user.blocked is None:
                insert_list.append(BlockedUser(
                    user_id=user.uuid,
                    block_type=block_type,
                    reason=reason,
                    expired_at=expired_at,
                ))
            else:
                if not user.blocked.is_tighter_constraint(block_type):
                    update_list.append(BlockedUser(
                        user_id=user.uuid,
                        block_type=block_type,
                        reason=reason,
                        expired_at=expired_at,
                    ))
        if insert_list:
            db.add_all(insert_list)
        if update_list:
            db.bulk_update_mappings(BlockedUser, update_list)
        db.flush()


blocked_user = CRUDBlockedUser(BlockedUser)
