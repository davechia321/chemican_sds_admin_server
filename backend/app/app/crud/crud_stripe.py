from typing import List, Union

import stripe

from app.core.config import settings


def stripe_webhook_show(
    payload,
    header,
    secret,
) -> stripe.PromotionCode:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    price = stripe.Webhook.construct_event(
        payload=payload,
        sig_header=header,
        secret=secret,
    )

    return price


def stripe_promotion_show(
    coupon_code: str = "",
) -> stripe.PromotionCode:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    price = stripe.PromotionCode.retrieve(coupon_code)

    return price


def stripe_promotion_index(
    coupon_code: str = "",
) -> List[stripe.PromotionCode]:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    promotions = stripe.PromotionCode.list(code=coupon_code)

    return promotions


def stripe_payment_method_index(
    customer_id: str = "",
) -> stripe.PaymentMethod:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    methods = stripe.Customer.list_payment_methods(
        customer_id,
        type="card",
    )

    return methods


def stripe_payment_method_delete(
    payment_method_id: str = "",
) -> stripe.PaymentMethod:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    method = stripe.PaymentMethod.detach(payment_method_id)

    return method


def stripe_price_show(
    price_id: str = "",
) -> stripe.Price:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    price = stripe.Price.retrieve(price_id)

    return price


def stripe_checkout_session_create(
    price_id: str = "",
    customer_id: str = "",
) -> stripe.checkout.Session:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    checkout_session = stripe.checkout.Session.create(
        line_items=[{"price": price_id, "quantity": 1}],
        mode="subscription",
        customer=customer_id,
        success_url=f"""
            {settings.ORIGIN_URL}?success=true&session_id={{CHECKOUT_SESSION_ID}}
        """,
        cancel_url=f"{settings.ORIGIN_URL}?canceled=true",
        allow_promotion_codes=True,
        payment_method_types=["card"],
    )
    return checkout_session


def stripe_customer_show(
    customer_id: str = "",
) -> stripe.Customer:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    price = stripe.Customer.retrieve(customer_id)

    return price


def stripe_customer_create(
    company_name: str = "",
    email: str = "",
    company_id: str = "",
) -> stripe.Customer:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    customer = stripe.Customer.create(
        description=company_name,
        email=email,
        name=company_name,
        metadata={"company_id": company_id},
    )
    return customer


def stripe_customer_update(
    customer_id: str = "",
    company_name: str = "",
    email: str = "",
) -> stripe.Customer:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    customer = stripe.Customer.modify(
        customer_id,
        description=company_name,
        email=email,
        name=company_name,
    )
    return customer


def stripe_customer_delete(customer_id: str = "") -> stripe.Customer:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    customer = stripe.Customer.delete(customer_id)

    return customer


def stripe_subscription_create(
    customer_id: str = "",
    price_id: str = "",
    company_id: str = "",
    currency: str = "JPY",
    payment_behavior: str = "error_if_incomplete",
    trial_end: Union[str, int] = "now",
) -> stripe.Subscription:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    subscription = stripe.Subscription.create(
        customer=customer_id,
        # JPY USD EUR
        currency=currency,
        payment_behavior=payment_behavior,
        trial_end=trial_end,
        items=[{"price": price_id}],
        metadata={"company_id": company_id},
    )

    return subscription


def stripe_subscription_show(
    subscription_id: str = "",
) -> stripe.Subscription:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    schedule = stripe.Subscription.retrieve(subscription_id)

    return schedule


def stripe_subscription_update(
    subscription_id: str = "",
    item_id: str = "",
    price_id: str = "",
    proration_date: int = 0,
    proration_behavior: str = "always_invoice",
) -> stripe.Subscription:
    """
    Args:
        subscriptoin_id(str):
            stripeのサブスクリプションデータに割り振られているsub_xxxxxという表記のid。デフォルトは空文字。
        item_id(str):
            stripeのサブスクリプションのデータ中に割り振られているip_xxxxxという表記のid。default ""
        price_id(str):
            stripeのサブスクリプションプランに割り振られているprice_xxxxxという表記のid。default ""

    Returns:
        stripe.Subscription : subscription Object
    """
    stripe.api_key = settings.STRIPE_SECRET_KEY

    subscription = stripe.Subscription.modify(
        subscription_id,
        items=[{"id": item_id, "price": price_id}],
        proration_date=proration_date,
        proration_behavior=proration_behavior,
    )

    return subscription


def stripe_subscription_delete(
    subscription_id: str = "",
) -> stripe.Subscription:
    """
    Args:
        subscriptoin_id(str):
            stripeのサブスクリプションデータに割り振られているsub_xxxxxという表記のid。デフォルトは空文字。

    Returns:
        stripe.Subscription : subscription Object
    """
    stripe.api_key = settings.STRIPE_SECRET_KEY

    subscription = stripe.Subscription.delete(subscription_id)

    return subscription


def stripe_subscription_schedule_show(
    subscription_schedule_id: str = "",
) -> stripe.SubscriptionSchedule:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    schedule = stripe.SubscriptionSchedule.retrieve(subscription_schedule_id)

    return schedule


def stripe_subscription_schedule_create(
    subscription_schedule: stripe.SubscriptionSchedule,
) -> stripe.SubscriptionSchedule:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    schedule = stripe.SubscriptionSchedule.create(**subscription_schedule)

    return schedule


def stripe_subscription_schedule_update(
    subscription_schedule_id: str = "",
    subscription_schedule: stripe.SubscriptionSchedule = {},
) -> stripe.SubscriptionSchedule:
    """
    Args:
        subscription_schedule_id(str):
            stripeのサブスクリプションのスケジュールデータに割り振られているsub_sched_xxxxxという表記のid。必須
        subscription_schedule(dict):
            phases(List[Dict]):
                items(List[Dict]):
                    price(str): price_xxxxから始まる価格データ
                    quantity(int): 数量データ。常に1
                start_date(int): UNIX TIMESTAMPで表されるフェーズの適用日時
                end_date(int): UNIX TIMESTAMPで表されるフェーズの終了日時
                iterations(int): phaseを繰り返す回数
    Returns:
        stripe.SubscriptionSchedule : stripe.SubscriptionSchedule Object
    """
    stripe.api_key = settings.STRIPE_SECRET_KEY

    schedule = stripe.SubscriptionSchedule.modify(
        subscription_schedule_id,
        **subscription_schedule,
    )

    return schedule


def stripe_billing_portal_session_create(
    customer_id: str = "",
    return_url: str = "",
    locale: str = "ja",
) -> stripe.billing_portal.Session:
    stripe.api_key = settings.STRIPE_SECRET_KEY

    session = stripe.billing_portal.Session.create(
        customer=customer_id,
        configuration=settings.STRIPE_CUSTOMER_PORTAL_CONFIG,
        return_url=return_url,
        locale=locale,
    )
    return session
