from typing import Optional

from pydantic import BaseModel


# Shared properties
class StripeBase(BaseModel):
    company_id: Optional[str] = None


# Properties to receive via API on creation
class StripeCreate(StripeBase):
    lookup_key: Optional[str] = ""


class StripeInDBBase(StripeBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


# Additional properties to return via API
class Stripe(StripeInDBBase):
    pass
