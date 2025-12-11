from datetime import datetime
from typing import List, Optional

from app.schemas.base import BaseSchema


class CompanySAMLConnectionBase(BaseSchema):
    id: Optional[int] = None
    company_id: str
    clerk_org_id: str
    domains: List[str]
    saml_type: str
    auto_provisioning_enabled: bool = False
    deleted_at: Optional[datetime] = None


class CompanySAMLConnectionCreate(CompanySAMLConnectionBase):
    pass


class CompanySAMLConnectionUpdate(CompanySAMLConnectionBase):
    pass
