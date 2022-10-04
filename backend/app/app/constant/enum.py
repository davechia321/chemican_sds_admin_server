from enum import IntEnum

from app.core.config import settings


class PlanId(IntEnum):
    FREE = 0
    STARTER = 1000
    BUSINESS = 2000
    ENTERPRISE = 3000

    def to_price_id(self):
        if self is self.FREE:
            return settings.STRIPE_PRICE_FREE
        if self is self.STARTER:
            return settings.STRIPE_PRICE_STARTER
        if self is self.BUSINESS:
            return settings.STRIPE_PRICE_BUSINESS
        if self is self.ENTERPRISE:
            return settings.STRIPE_PRICE_ENTERPRISE

    def from_price_id(price_id: str):
        if price_id == settings.STRIPE_PRICE_FREE:
            return PlanId.FREE
        if price_id == settings.STRIPE_PRICE_STARTER:
            return PlanId.STARTER
        if price_id == settings.STRIPE_PRICE_BUSINESS:
            return PlanId.BUSINESS
        if price_id == settings.STRIPE_PRICE_ENTERPRISE:
            return PlanId.ENTERPRISE
