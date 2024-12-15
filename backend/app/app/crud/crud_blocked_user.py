from sqlalchemy.orm import Session

from app import crud
from app.crud.base import CRUDBase
from app.models import BlockedUser
from app.schemas import BlockedUserBulkCreate, BlockedUserCreate, BlockedUserUpdate


class CRUDBlockedUser(CRUDBase[BlockedUser, BlockedUserCreate, BlockedUserUpdate]):
    def create_or_update_bulk(self, db: Session, *, obj_in: BlockedUserBulkCreate):
        company_users = crud.user.get_all_by_company_id(db, company_id=obj_in.company_id)

        insert_list = []
        update_list = []
        for user in company_users:
            if user.blocked is None:
                insert_list.append(BlockedUser(
                    user_id=user.uuid,
                    block_type=obj_in.block_type,
                    reason=obj_in.reason,
                    expired_at=obj_in.expired_at,
                ))
            else:
                if not user.blocked.is_tighter_constraint(obj_in.block_type):
                    update_list.append(BlockedUser(
                        user_id=user.uuid,
                        block_type=obj_in.block_type,
                        reason=obj_in.reason,
                        expired_at=obj_in.expired_at,
                    ))
        db.add_all(insert_list)
        db.bulk_update_mappings(BlockedUser, update_list)
        db.flush()


blocked_user = CRUDBlockedUser(BlockedUser)
