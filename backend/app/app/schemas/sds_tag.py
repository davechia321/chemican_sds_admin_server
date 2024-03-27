from pydantic import BaseModel
from datetime import datetime

class SdsTagBase(BaseModel):
  company_id: str
  sds_id: str
  tag_id: int

class SdsTagCreate(SdsTagBase):
  pass

class SdsTagUpdate(BaseModel):
  pass

class SdsTagRequest(BaseModel):
  id: int