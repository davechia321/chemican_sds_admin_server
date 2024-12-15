from datetime import datetime
from typing import Optional

from app.schemas import BaseSchema


class BlockedUserBase(BaseSchema):
    user_id: str
    block_type: int
    reason: str
    expired_at: Optional[datetime] = None


class BlockedUserCreate(BlockedUserBase):
    pass


class BlockedUserBulkCreate(BaseSchema):
    company_id: str
    block_type: int
    reason: Optional[str] = ""
    expired_at: Optional[datetime] = None


class BlockedUserUpdate(BlockedUserBase):
    pass
