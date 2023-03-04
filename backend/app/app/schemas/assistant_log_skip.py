from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class AssistantLogSkipBase(BaseModel):
    id: int
    user_id: str
    sds_id: str
    comment: str


# Properties to receive via API on creation
class AssistantLogSkipCreate(AssistantLogSkipBase):
    id: Optional[int]
    user_id: str
    sds_id: str
    comment: str

