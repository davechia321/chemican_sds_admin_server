from typing import Optional

from app.schemas.base import BaseSchema

# Shared properties


class StripeBase(BaseSchema):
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
