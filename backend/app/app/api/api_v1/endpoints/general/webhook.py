import datetime

from fastapi import APIRouter, Depends, Header, HTTPException, Request
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.enum import PlanId
from app.core.config import settings
from app.crud.crud_stripe import (
    stripe_subscription_schedule_show,
    stripe_subscription_schedule_update,
    stripe_subscription_show,
    stripe_webhook_show,
)
from app.schemas.company import CompanyUpdate
from app.plugin.cloud_logger import CloudLogger

router = APIRouter()
cloud_logger = CloudLogger()


@router.post(
    "/subscription",
    response_model=schemas.company.CompanyResponse,
)
async def update_company_subscription_phase(
    *,
    db: Session = Depends(deps.get_db),
    request: Request,
    stripe_signature: str = Header(str),
):
    """
    Returns:
        Company : Company model
    Note:
        stripeからcustomer.subscription.updateのwebhookが発行されたらこのAPIでキャッチする。
        plan_id, next_paid_at, renewed_atを更新する
    """
    try:
        payload = await request.body()
        event = stripe_webhook_show(
            payload=payload,
            header=stripe_signature,
            secret=settings.STRIPE_WEBHOOK_SECRET_KEY,
        )
        if event["type"] != "customer.subscription.updated":
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        customer_id = event["data"]["object"]["customer"]
        next_paid_at = datetime.datetime.fromtimestamp(
            event["data"]["object"]["current_period_end"]
        )
        plan_id = PlanId.from_price_id(
            price_id=event["data"]["object"]["items"]["data"][0]["price"]["id"],
        )

        # phaseを確認して、現在のphase終了後にプランが設定されてなかったら、自動で追加する
        subscription_id = event["data"]["object"]["id"]
        subscription = stripe_subscription_show(
            subscription_id=subscription_id,
        )
        prev_subscription_schedule = stripe_subscription_schedule_show(
            subscription_schedule_id=subscription["schedule"]
        )
        renewed_at = datetime.datetime.fromtimestamp(
            prev_subscription_schedule["current_phase"]["end_date"]
        )

        if len(prev_subscription_schedule["phases"]) == 1:
            # 現在と同じphaseを追加する処理
            stripe_subscription_schedule_update(
                subscription_schedule_id=prev_subscription_schedule["id"],
                subscription_schedule=dict(
                    proration_date=None,
                    phases=[
                        # 現在のphase(更新)
                        prev_subscription_schedule["phases"][0],
                        # 次のphase(更新)
                        {
                            "items": [
                                {
                                    "price": prev_subscription_schedule["phases"][0][
                                        "items"
                                    ][0]["price"],
                                    "quantity": 1,
                                },
                            ],
                            "start_date": prev_subscription_schedule["phases"][0][
                                "end_date"
                            ],
                            "iterations": settings.STRIPE_SUBSCRIPTION_ITERATION,  # noqa
                        },
                    ],
                ),
            )

        prev_company = crud.company.get_by_customer_id(
            db=db,
            customer_id=customer_id,
        )
        if prev_company is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        # companyテーブルのplan_id, next_paid_at, renewed_atのみをアップデート
        obj_in_company = CompanyUpdate(
            uuid=prev_company.uuid,
            name=prev_company.name,
            phone=prev_company.phone,
            customer_id=prev_company.customer_id,
            subscription_id=prev_company.subscription_id,
            plan_id=plan_id,
            next_paid_at=next_paid_at,
            renewed_at=renewed_at,
        )

        # DBのアップデート
        next_company = crud.company.update(
            db,
            db_obj=prev_company,
            obj_in=obj_in_company,
        )

        res = jsonable_encoder(next_company)
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        raise HTTPException(
            status_code=500,
            detail="Server error",
        )
