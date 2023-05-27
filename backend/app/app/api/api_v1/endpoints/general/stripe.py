import time
from typing import Union

import stripe
from fastapi import APIRouter, Body, Form
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse

from app import schemas
from app.core.config import settings
from app.crud.crud_stripe import (
    stripe_checkout_session_create,
    stripe_customer_create,
    stripe_customer_show,
    stripe_customer_update,
    stripe_payment_method_index,
    stripe_price_show,
    stripe_promotion_index,
    stripe_subscription_create,
    stripe_subscription_schedule_create,
    stripe_subscription_schedule_show,
    stripe_subscription_schedule_update,
    stripe_subscription_show,
    stripe_subscription_update,
)
from app.plugin.cloud_logger import CloudLogger

router = APIRouter()
cloud_logger = CloudLogger()


@router.get("/price/{price_id}", response_model=schemas.Stripe)
def price_show(
    price_id: str,
):
    try:
        price = stripe_price_show(
            price_id=price_id,
        )

        res = jsonable_encoder(price)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )


@router.get("/customer/{customer_id}", response_model=schemas.Stripe)
def customer_show(
    customer_id: str,
):
    try:
        customer = stripe_customer_show(
            customer_id=customer_id,
        )

        res = jsonable_encoder(customer)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )


@router.get(
    "/customer/{customer_id}/payment/method",
    response_model=schemas.Stripe,
)
def payment_methods_index(
    customer_id: str,
):
    try:
        customer = stripe_payment_method_index(
            customer_id=customer_id,
        )

        res = jsonable_encoder(customer)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )


@router.post("/checkout/create", response_model=schemas.Stripe)
def create_checkout_session(
    price_id: str = Body(default=""),
    customer_id: str = Body(default=""),
):
    try:
        stripe.api_key = settings.STRIPE_SECRET_KEY
        checkout_session = stripe_checkout_session_create(
            price_id=price_id,
            customer_id=customer_id,
        )

        res = jsonable_encoder(checkout_session)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )


@router.post("/customer", response_model=schemas.Stripe)
def customer_create(
    company_id: str = Form(default=""),
    company_name: str = Form(default=""),
    email: str = Form(default=""),
):
    try:
        customer = stripe_customer_create(
            company_id=company_id,
            company_name=company_name,
            email=email,
        )

        res = jsonable_encoder(customer)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )


@router.put("/customer/{customer_id}", response_model=schemas.Stripe)
def customer_update(
    customer_id: str,
    company_name: str = Form(default=""),
    email: str = Form(default=""),
):
    try:
        customer = stripe_customer_update(
            customer_id=customer_id,
            company_name=company_name,
            email=email,
        )

        res = jsonable_encoder(customer)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )


@router.get("/subscription/{subscription_id}", response_model=schemas.Stripe)
def subscription_show(
    subscription_id: str,
):
    try:
        customer = stripe_subscription_show(
            subscription_id=subscription_id,
        )

        res = jsonable_encoder(customer)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )


@router.post("/subscription", response_model=schemas.Stripe)
def subscription_create(
    customer_id: str = Form(default=""),
    price_id: str = Form(default=""),
    company_id: str = Form(default=""),
    currency: str = Form(default="JPY"),
    payment_behavior: str = Form(default="error_if_incomplete"),
    trial_end: Union[str, int] = Form(default="now"),
):
    try:
        subscription = stripe_subscription_create(
            customer_id=customer_id,
            price_id=price_id,
            company_id=company_id,
            currency=currency,
            payment_behavior=payment_behavior,
            trial_end=trial_end,
        )

        res = jsonable_encoder(subscription)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )


@router.put("/subscription/{subscription_id}", response_model=schemas.Stripe)
def update_subscription(
    subscription_id: str,
    price_id: str = Form(default=""),
):
    try:
        stripe.api_key = settings.STRIPE_SECRET_KEY

        prev_subscription: stripe.Subscription = stripe_subscription_show(
            subscription_id=subscription_id,
        )
        prev_price: stripe.Price = stripe_price_show(
            price_id=prev_subscription["items"]["data"][0]["price"]["id"]
        )
        next_price: stripe.Price = stripe_price_show(price_id=price_id)

        if next_price["unit_amount"] > prev_price["unit_amount"]:
            # アップグレード
            next_subscription = stripe_subscription_update(
                subscription_id=subscription_id,
                item_id=prev_subscription["items"]["data"][0].id,
                price_id=price_id,
                proration_behavior="always_invoice",
                proration_date=int(time.time()),
            )
        else:
            # ダウングレード
            next_subscription = stripe_subscription_update(
                subscription_id=subscription_id,
                item_id=prev_subscription["items"]["data"][0].id,
                price_id=price_id,
                proration_behavior="none",
                proration_date=None,
            )

        res = jsonable_encoder(next_subscription)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )


@router.get(
    "/subscription/schedule/{subscription_schedule_id}",
    response_model=schemas.Stripe,
)
def subscription_schedule_show(
    subscription_schedule_id: str,
):
    try:
        customer = stripe_subscription_schedule_show(
            subscription_schedule_id=subscription_schedule_id,
        )

        res = jsonable_encoder(customer)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )


@router.post("/subscription/schedule/create", response_model=schemas.Stripe)
def create_subscription_schedule_create(
    price_id: str = Form(default=""),
    customer_id: str = Form(default=""),
    company_id: str = Form(default=""),
    description: str = Form(default=""),
    coupon_code: str = Form(default=None),
):
    """
    Args:
        price_id(str): stripeのサブスクリプションデータに割り振られているprice_xxxxxという表記のid。デフォルトは空文字。
        customer_id(str): stripeのサブスクリプションのデータ中に割り振られているcus_xxxxxという表記のid。default ""
        company_id(str): SDS Scan側の企業IDに振られているuuid。default ""
        coupon_code(str): クーポンコード default None

    Returns:
        stripe.SubscriptionSchedule : stripe.SubscriptionSchedule Object
    Note:
        クーポンが存在しない場合はエラーは発生させずに、クーポン無しでサブスクリプションを開始する
    """
    try:
        stripe.api_key = settings.STRIPE_SECRET_KEY

        coupon_id = None
        if coupon_code is not None:
            promotions = stripe_promotion_index(coupon_code=coupon_code)
            if len(promotions["data"]) > 0:
                coupon_id = promotions["data"][0]["coupon"]["id"]

        schedule = stripe_subscription_schedule_create(
            dict(
                customer=customer_id,
                end_behavior="release",
                start_date=int(time.time()),
                phases=[
                    {
                        "items": [
                            {
                                "price": price_id,
                                "quantity": 1,
                            },
                        ],
                        "iterations": settings.STRIPE_SUBSCRIPTION_ITERATION,
                        "coupon": coupon_id,
                    },
                ],
                metadata={
                    "company_id": company_id,
                },
                default_settings={
                    "description": description,
                },
            )
        )

        res = jsonable_encoder(schedule)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )


@router.put(
    "/subscription/schedule/{subscription_schedule_id}",
    response_model=schemas.Stripe,
)
def update_subscription_schedule(
    subscription_schedule_id: str,
    price_id: str = Form(default=""),
):
    """
    Args:
        subscription_schedule_id(str):
            stripeのサブスクリプションスケジュールのデータ中に割り振られているsub_sched_xxxxxという表記のid。
            default ""
        price_id(str):
            stripeのサブスクリプションデータに割り振られているprice_xxxxxという表記のid。
            デフォルトは空文字。

    Returns:
        stripe.SubscriptionSchedule : stripe.SubscriptionSchedule Object
    Note:
        アップグレードは今のプランをアップグレードし、ダウングレードは次回更新以降の契約をダウングレードする。
        そのため、ダウングレードはscheduleを追加する処理になる
    """
    try:
        stripe.api_key = settings.STRIPE_SECRET_KEY

        prev_schedule: stripe.SubscriptionSchedule = stripe_subscription_schedule_show(
            subscription_schedule_id=subscription_schedule_id
        )
        prev_price: stripe.Price = stripe_price_show(
            price_id=prev_schedule["phases"][0]["items"][0]["price"]
        )
        next_price: stripe.Price = stripe_price_show(price_id=price_id)

        if next_price["unit_amount"] > prev_price["unit_amount"]:
            # アップグレード
            next_schedule = stripe_subscription_schedule_update(
                subscription_schedule_id=subscription_schedule_id,
                subscription_schedule=dict(
                    proration_date=None,
                    phases=[
                        {
                            "items": [
                                {
                                    "price": price_id,
                                    "quantity": 1,
                                },
                            ],
                            "start_date": prev_schedule["phases"][0]["start_date"],
                            "end_date": prev_schedule["phases"][0]["end_date"],
                        },
                    ],
                ),
            )
        else:
            # ダウングレード
            next_schedule = stripe_subscription_schedule_update(
                subscription_schedule_id=subscription_schedule_id,
                subscription_schedule=dict(
                    proration_date=None,
                    phases=[
                        # 現在のphase(更新)
                        prev_schedule["phases"][0],
                        # 次のphase(更新)
                        {
                            "items": [
                                {
                                    "price": price_id,
                                    "quantity": 1,
                                },
                            ],
                            "start_date": prev_schedule["phases"][0]["end_date"],
                            "iterations": settings.STRIPE_SUBSCRIPTION_ITERATION,
                        },
                    ],
                ),
            )

        res = jsonable_encoder(next_schedule)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )


@router.put(
    "/subscription/schedule/{subscription_schedule_id}/cancel",
    response_model=schemas.Stripe,
)
def cancel_subscription_schedule(
    subscription_schedule_id: str,
):
    """
    Args:
        subscription_schedule_id(str):
            stripeのサブスクリプションスケジュールのデータ中に割り振られている
            sub_sched_xxxxxという表記のid
            default ""

    Returns:
        stripe.SubscriptionSchedule : stripe.SubscriptionSchedule Object
    Note:
        退会用のAPI
        無料アカウントの状態でなければ退会できない
    """
    try:
        stripe.api_key = settings.STRIPE_SECRET_KEY

        prev_schedule: stripe.SubscriptionSchedule = stripe_subscription_schedule_show(
            subscription_schedule_id=subscription_schedule_id
        )
        if (
            prev_schedule["phases"][0]["items"][0]["price"]
            != settings.STRIPE_PRICE_FREE
        ):
            return JSONResponse(
                status_code=400,
                content="Bad Request",
            )

        schedule = stripe_subscription_schedule_update(
            subscription_schedule_id=subscription_schedule_id,
            subscription_schedule=dict(
                end_behavior="cancel",
            ),
        )

        res = jsonable_encoder(schedule)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )


@router.post("/portal/config", response_model=schemas.Stripe)
def create_billing_portal_config(
    url: str = Form(default=None),
):
    """
    Args:
        url(str): ポータルから戻るときのURL
    Returns:
        stripe.billing_portal.Configuration : stripe.billing_portal.Configuration Object
    """
    try:
        stripe.api_key = settings.STRIPE_SECRET_KEY

        configuration = stripe.billing_portal.Configuration.create(
            features={
                "customer_update": {
                    "enabled": True,
                    "allowed_updates": [
                        "email",
                        "address",
                        "shipping",
                        "phone",
                        "tax_id",
                    ],
                },
                "invoice_history": {"enabled": True},
                "payment_method_update": {"enabled": True},
                "subscription_cancel": {"enabled": False},
                "subscription_pause": {"enabled": False},
            },
            default_return_url=url,
            business_profile={
                "privacy_policy_url": "https://sdsocr.com/#/privacypolicy",
                "terms_of_service_url": "https://sdsocr.com/#/terms",
            },
        )

        res = jsonable_encoder(configuration)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=500,
            content="Server error",
        )
