import uuid
from typing import Any

from fastapi import APIRouter, Body, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.enum import PlanId
from app.core.config import settings
from app.crud.crud_stripe import stripe_customer_create
from app.plugin.slack import sendSlackNotification
from app.schemas.company import CompanyCreate
from app.schemas.user import UserCreate

router = APIRouter()


@router.post("/", response_model=schemas.Company)
def create_company_with_user(
    *,
    db: Session = Depends(deps.get_db),
    name: str = Body(...),
    password: str = Body(...),
    company_name: str = Body(...),
    email: EmailStr = Body(...),
) -> Any:
    try:
        user = crud.user.get_by_email(db, email=email)
        if user:
            raise HTTPException(
                status_code=400,
                detail="The user with this username already exists in the system.",
            )

        company_id = str(uuid.uuid4())
        user_id = str(uuid.uuid4())
        customer = stripe_customer_create(
            company_id=company_id,
            company_name=company_name,
            email=email,
        )

        obj_in_company = CompanyCreate(
            uuid=company_id,
            name=company_name,
            phone="",
            customer_id=customer["id"],
            next_paid_at=None,
            plan_id=PlanId.FREE,
            subscription_id="",
        )
        obj_in_user = UserCreate(
            uuid=user_id,
            name=name,
            email=email,
            company_id=company_id,
            password=password,
            is_active=True,
            is_superuser=False,
        )
        company = crud.company.create_with_user(
            db,
            obj_in_company=obj_in_company,
            obj_in_user=obj_in_user,
        )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"新規ユーザーが登録されました\n企業名: {company_name}\nユーザー名: {name}\nEmail: {email}",
        )

        res = jsonable_encoder(company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
