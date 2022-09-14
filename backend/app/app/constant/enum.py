from enum import IntEnum

from app.core.config import settings


class PlanId(IntEnum):
    NOT_SUBSCRIBED = 0
    FREE = 1000
    STANDARD = 2000
    SPECIAL = 3000

    def to_price_id(self):
        if self is self.NOT_SUBSCRIBED:
            return ""
        if self is self.FREE:
            return settings.STRIPE_PRICE_FREE
        if self is self.STANDARD:
            return settings.STRIPE_PRICE_STANDARD
        if self is self.SPECIAL:
            return settings.STRIPE_PRICE_SPECIAL

    def from_price_id(price_id: str):
        if price_id == "":
            return PlanId.NOT_SUBSCRIBED
        if price_id == settings.STRIPE_PRICE_FREE:
            return PlanId.FREE
        if price_id == settings.STRIPE_PRICE_STANDARD:
            return PlanId.STANDARD
        if price_id == settings.STRIPE_PRICE_SPECIAL:
            return PlanId.SPECIAL
