from datetime import datetime
from typing import Optional

from pydantic import BaseModel


# Shared properties
class AssistantLogCannotAnalysisBase(BaseModel):
    id: int
    user_id: str
    sds_id: str
    comment: str


# Properties to receive via API on creation
class AssistantLogCannotAnalysisCreate(AssistantLogCannotAnalysisBase):
    id: Optional[int]
    user_id: str
    sds_id: str
    comment: str

