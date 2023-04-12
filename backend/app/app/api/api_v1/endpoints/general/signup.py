import uuid
from typing import Any

from app import crud, schemas
from app.api import deps
from app.constant.enum import PlanId, RoleId
from app.core.config import settings
from app.crud.crud_stripe import stripe_customer_create
from app.plugin.aws import send_email
from app.plugin.slack import sendSlackNotification
from app.schemas.company import CompanyCreate
from app.schemas.user import UserCreate
from fastapi import APIRouter, Body, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

router = APIRouter()


@router.post("/", response_model=schemas.Company)
def create_company_with_user(
    *,
    db: Session = Depends(deps.get_db),
    first_name: str = Body(...),
    last_name: str = Body(...),
    middle_name: str = Body(...),
    department: str = Body(...),
    position: str = Body(...),
    phone: str = Body(...),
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
            phone=phone,
            customer_id=customer["id"],
            next_paid_at=None,
            plan_id=PlanId.FREE,
            subscription_id="",
            subscribed_at=None,
            renewed_at=None,
        )
        obj_in_user = UserCreate(
            uuid=user_id,
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            email=email,
            company_id=company_id,
            password=password,
            is_active=True,
            role_id=RoleId.DEFAULT,
            department=department,
            position=position,
            phone=phone,
        )
        company = crud.company.create_with_user(
            db,
            obj_in_company=obj_in_company,
            obj_in_user=obj_in_user,
        )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"新規ユーザーが登録されました\n企業名: {company_name}\n氏名: {last_name + first_name}\nEmail: {email}\n部署名: {department}\n役職: {position}\n電話番号: {phone}",  # noqa
        )
        send_email(
            toList=[email],
            subject=f"[ケミカンSDS-OCR]アカウント作成完了 - {last_name}様",
            content=f"""
{last_name}様

お世話になります。
ケミカンSDS-OCRです。

ご登録いただいた内容でアカウント作成が完了いたしました。
ログインいただくと化学物質の検索ができます。

ログイン画面はこちらです。
https://sdsocr.com/#/login

どうぞよろしくお願いいたします。


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
◆◇ケミカンSDS-OCRへの登録手順◇◆
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
登録から使用までは簡単3ステップ!!
1. https://sdsocr.com/#/signup にアクセス
2. 登録フォームに入力して、「登録してSDS OCRを無料で使う」をクリック
3. 登録後、すぐにSDS-OCRを使用することができます！（無料プランは上限10件のみ）

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

株式会社ケミカン： https://goodmoneyger.com/
ケミカンSDS-OCR： https://sdsocr.com/
お問い合わせ先：support@sdsocr.com

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

===================================
株式会社ケミカン
〒104-0045
東京都中央区築地 3-7-1
===================================
""",
        )

        res = jsonable_encoder(company)
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
