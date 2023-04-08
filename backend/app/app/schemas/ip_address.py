from pydantic import BaseModel


class IpAddress(BaseModel):
    ip_address: str
