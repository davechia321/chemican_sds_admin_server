from typing import Optional

from pydantic import BaseModel


# Shared properties
class WhitelistIpBase(BaseModel):
    company_id: Optional[str] = None
    ip_address: Optional[str] = None
    name: Optional[str] = None


# Properties to receive via API on creation
class WhitelistIpCreate(WhitelistIpBase):
    company_id: str
    ip_address: str
    name: str


# Properties to receive via API on update
class WhitelistIpUpdate(WhitelistIpBase):
    pass


class WhitelistIpDelete(WhitelistIpBase):
    pass


class WhitelistIpInDBBase(WhitelistIpBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class WhitelistIp(WhitelistIpInDBBase):
    pass


# Additional properties stored in DB
class WhitelistIpInDB(WhitelistIpInDBBase):
    pass
