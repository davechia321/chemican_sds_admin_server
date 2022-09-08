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
