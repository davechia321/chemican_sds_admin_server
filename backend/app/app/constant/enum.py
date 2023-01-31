from typing import List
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

    @classmethod
    def from_price_id(cls, price_id):
        if price_id == settings.STRIPE_PRICE_FREE:
            return cls.FREE
        if price_id == settings.STRIPE_PRICE_STARTER:
            return cls.STARTER
        if price_id == settings.STRIPE_PRICE_BUSINESS:
            return cls.BUSINESS
        if price_id == settings.STRIPE_PRICE_ENTERPRISE:
            return cls.ENTERPRISE

    def to_max_upload(self):
        if self is self.FREE:
            return 10
        if self is self.STARTER:
            return 1000
        if self is self.BUSINESS:
            return 4000
        if self is self.ENTERPRISE:
            # 上限無しを表したいが、JavascriptのInfinityがpythonには存在しないため、事実上無限の値を入力しておく
            return 1000000000
        return 10

    def to_string(self) -> str:
        if self is self.FREE:
            return "無料プラン"
        if self is self.STARTER:
            return "スタータープラン"
        if self is self.BUSINESS:
            return "ビジネスプラン"
        if self is self.ENTERPRISE:
            return "エンタープライズプラン"
        return ""

    def to_quotation(self) -> str:
        if self is self.FREE:
            return ""
        elif self is self.STARTER:
            return settings.QUOTATION_STARTER
        elif self is self.BUSINESS:
            return settings.QUOTATION_BUSINESS
        elif self is self.ENTERPRISE:
            return settings.QUOTATION_ENTERPRISE
        else:
            return ""


class StatusId(IntEnum):
    DEFAULT = 0
    PROCESSING = 10000
    ANALIZED = 20000
    ASSISTANT_CHECKING = 30000
    ASSISTANT_DONE = 40000
    CROSSCHECKING = 50000
    CROSSCHECK_DONE = 60000
    PROCESSED = 70000
    COMPLETED = 80000
    ERROR = 90000

    @classmethod
    def to_list(cls) -> List[int]:
        return [
            cls.DEFAULT,
            cls.PROCESSING,
            cls.ANALIZED,
            cls.ASSISTANT_CHECKING,
            cls.ASSISTANT_DONE,
            cls.CROSSCHECKING,
            cls.CROSSCHECK_DONE,
            cls.PROCESSED,
            cls.COMPLETED,
            cls.ERROR,
        ]

    def to_string(self) -> str:
        if self is self.DEFAULT:
            return ""
        if self is self.PROCESSING:
            return "分析前"
        if self is self.ANALIZED:
            return "分析中"
        if self is self.ASSISTANT_CHECKING:
            return "分析中"
        if self is self.ASSISTANT_DONE:
            return "分析中"
        if self is self.CROSSCHECKING:
            return "分析中"
        if self is self.CROSSCHECK_DONE:
            return "分析完了"
        if self is self.PROCESSED:
            return "編集中"
        if self is self.COMPLETED:
            return "完了"
        if self is self.ERROR:
            return "エラー発生"
        return ""


class RoleId(IntEnum):
    DEFAULT = 0
    ASSISTANT = 7000000
    SUPERVISOR = 8000000
    ADMIN = 9000000
