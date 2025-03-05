from datetime import datetime
from typing import Optional

from app.schemas import BaseSchema


class UsedUserTokenCreate(BaseSchema):
    id: str
    user_id: str
    company_id: str
    type: int
    expired_at: Optional[datetime] = None
