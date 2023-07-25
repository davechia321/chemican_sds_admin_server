import os
import uuid
from datetime import timedelta
from typing import Any

from app import crud, schemas
from app.api import deps
from app.constant.enum import PlanId, RoleId
from app.constant.regex import PASSWORD_PATTERN
from app.core.config import settings
from app.crud.crud_stripe import stripe_customer_create
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from app.plugin.hubspot import (api_search_contact_by_email,
                                api_update_contact_status, create_new_contact)
from app.plugin.slack import sendSlackNotification
from app.schemas.company import CompanyCreate
from app.schemas.user import UserCreate, UserUpdate
from app.utils import generate_jwt_token, verify_jwt_token
from fastapi import APIRouter, Body, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


@router.post("", response_model=schemas.Company)
def create_company_with_user(
    *,
    db: Session = Depends(deps.get_db),
    first_name: str = Body(...),
    last_name: str = Body(...),
    middle_name: str = Body(...),
    department: str = Body(...),
    position: str = Body(...),
    phone: str = Body(...),
    password: str = Body(default="11AAaa!!", regex=PASSWORD_PATTERN),
    company_name: str = Body(...),
    email: EmailStr = Body(...),
) -> Any:
    try:
        user = crud.user.get_by_email(db, email=email)
        if user:
            return JSONResponse(
                status_code=400,
                content="The user with this username already exists in the system.",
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
            is_active=False,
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

        contact = api_search_contact_by_email(email)
        contact_exists = contact.total > 0

        if contact_exists:
            contact_id = contact.results[0].id
            hs_lead_status = contact.results[0].properties["hs_lead_status"]
            hubspot_url = (
                f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
            )
        else:
            service_name = "無料プラン"
            contact = create_new_contact(
                mail=email,
                company=company_name,
                phone=phone,
                firstname=first_name,
                lastname=last_name,
                service_name=service_name,
            )

            if contact is None:
                hubspot_url = "Error：詳細を確認してください"
            else:
                contact_id = contact.id
                hs_lead_status = contact.properties.get("hs_lead_status")
                # hs_lead_statusがNoneの場合のみステータスをNEWに変更する
                if hs_lead_status is None:
                    contact = api_update_contact_status(
                        contact_id=contact_id, status="NEW"
                    )
                hubspot_url = (
                    f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
                )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"新規ユーザーが登録されました\n企業名: {company_name}\n氏名: {last_name + first_name}\nEmail: {email}\n部署名: {department}\n役職: {position}\n電話番号: {phone}\nHubspot URL: {hubspot_url}",  # noqa
        )

        activation_token = generate_jwt_token(email=email, delta=timedelta(hours=24))
        send_email(
            toList=[email],
            subject=f"[ケミカン]アカウントのアクティベーションをお願いします - {last_name}様",
            mime_type="html",
            content=f"""
{last_name}様<br>
<br>
お世話になります。<br>
ケミカンの利用にはアカウントのアクティベーションが必要となります。<br>
<a href="{settings.ORIGIN_URL}/#/signup/activation?token={activation_token}">こちら</a>からアカウントのアクティベーションをお願いします。<br><br>
※アクティベーションの有効期限は24時間です。<br>
<br>
SDSのデータ化は簡単２ステップです。<br>
1. {settings.ORIGIN_URL}/#/login にログイン<br>
2. データ化したいSDSをアップロード（無料プランは上限10件）<br>
<br>
ケミカンの詳しい使い方については、以下のURLのガイドをご覧ください。<br>
https://www.canva.com/design/DAFZOAnwzW8/2N0suO5sUNr08XrC237fnA/edit?utm_content=DAFZOAnwzW8&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton<br>
<br>
なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。<br>
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。<br>
<br>
ケミカンについて、オンラインで詳しくご説明することも可能です。<br>
以下の日程調整ツールでご都合の良い日時を1つお選びください。<br>
<br>
https://meeting.eeasy.jp/t-shimizu/online<br>
<br>
どうぞよろしくお願いいたします。<br>
<br>
※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
あらかじめご了承ください。<br>
<br>
===================================<br>
株式会社ケミカン<br>
〒104-0045<br>
東京都中央区築地 3-7-1<br>
<br>
会社ウェブサイト： https://goodmoneyger.com/<br>
ケミカンウェブサイト： https://sdsocr.com/<br>
お問い合わせ： sds-support@chemican.net<br>
===================================<br>
""",
        )

        db.commit()
        obj_in_company.users = [obj_in_user]

        res = jsonable_encoder(obj_in_company)
        return JSONResponse(content=res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.put("/activation")
def activate_user(
    *,
    db: Session = Depends(deps.get_db),
    token: str = Body(default="", embed=True),
) -> Any:
    try:
        decrypted_token = verify_jwt_token(token)
        if not decrypted_token:
            return JSONResponse(status_code=400, content="不正なトークンです")

        email = decrypted_token["sub"]
        expired_at = datetime.fromtimestamp(decrypted_token["exp"], timezone.utc)
        if expired_at < datetime.now(timezone.utc):
            return JSONResponse(status_code=400, content="トークンの有効期限が切れています。再度アクティベーションのメールを送信してください。")

        user = crud.user.get_by_email(db, email=email)
        if not user:
            return JSONResponse(
                status_code=400,
                content="The user with this username already exists in the system.",
            )


        obj_in_user = UserUpdate(
            uuid=user.uuid,
            first_name=user.first_name,
            last_name=user.last_name,
            middle_name=user.middle_name,
            email=user.email,
            company_id=user.company_id,
            is_active=True,
            role_id=user.role_id,
            department=user.department,
            position=user.position,
            phone=user.phone,
        )
        user = crud.user.update(db, db_obj=user, obj_in=obj_in_user)

        send_email(
            toList=[email],
            subject=f"[ケミカン]アカウント作成完了 - {user.last_name}様",
            mime_type="html",
            content=f"""
{user.last_name}様<br>
<br>
お世話になります。<br>
ケミカンのアカウント作成が完了いたしました。<br>
本日から2週間、SDSは10枚までなら無料でデータ化できます。<br>
ログインして、ぜひSDSをスキャンしてみてください。<br>
<br>
——<br>
ログイン画面はこちらです。<br>
{settings.ORIGIN_URL}/#/login<br>
<br>
ログインメールアドレスはこちらです。<br>
{email}<br>
<br>
ログインパスワードは、お客様が設定されたパスワードまたは招待メールに記載されております。<br>
——<br>
<br>
SDSのデータ化は簡単２ステップです。<br>
1. {settings.ORIGIN_URL}/#/login にログイン<br>
2. データ化したいSDSをアップロード（無料プランは上限10件）<br>
<br>
ケミカンの詳しい使い方については、以下のURLのガイドをご覧ください。<br>
https://www.canva.com/design/DAFZOAnwzW8/2N0suO5sUNr08XrC237fnA/edit?utm_content=DAFZOAnwzW8&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton<br>
<br>
なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。<br>
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。<br>
<br>
ケミカンについて、オンラインで詳しくご説明することも可能です。<br>
以下の日程調整ツールでご都合の良い日時を1つお選びください。<br>
<br>
https://meeting.eeasy.jp/t-shimizu/online<br>
<br>
どうぞよろしくお願いいたします。<br>
<br>
※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
あらかじめご了承ください。<br>
<br>
===================================<br>
株式会社ケミカン<br>
〒104-0045<br>
東京都中央区築地 3-7-1<br>
<br>
会社ウェブサイト： https://goodmoneyger.com/<br>
ケミカンウェブサイト： https://sdsocr.com/<br>
お問い合わせ： sds-support@chemican.net<br>
===================================<br>
""",
        )

        db.commit()

        return JSONResponse(content={})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.post("/activation/regeneration")
def regenerate_activation_email(
    *,
    db: Session = Depends(deps.get_db),
    token: str = Body(default="", embed=True),
) -> Any:
    try:
        decrypted_token = verify_jwt_token(token)
        if not decrypted_token:
            return JSONResponse(status_code=400, content="不正なアクセスです。")

        email = decrypted_token["sub"]
        user = crud.user.get_by_email(db, email=email)
        if not user:
            return JSONResponse(
                status_code=400,
                content="このユーザーは存在しません",
            )

        send_email(
            toList=[email],
            subject=f"[ケミカン]アカウント作成完了 - {user.last_name}様",
            mime_type="html",
            content=f"""
{user.last_name}様<br>
<br>
お世話になります。<br>
ケミカンのアカウント作成が完了いたしました。<br>
本日から2週間、SDSは10枚までなら無料でデータ化できます。<br>
ログインして、ぜひSDSをスキャンしてみてください。<br>
<br>
——<br>
ログイン画面はこちらです。<br>
{settings.ORIGIN_URL}/#/login<br>
<br>
ログインメールアドレスはこちらです。<br>
{email}<br>
<br>
ログインパスワードは、お客様が設定されたパスワードまたは招待メールに記載されております。<br>
——<br>
<br>
SDSのデータ化は簡単２ステップです。<br>
1. {settings.ORIGIN_URL}/#/login にログイン<br>
2. データ化したいSDSをアップロード（無料プランは上限10件）<br>
<br>
ケミカンの詳しい使い方については、以下のURLのガイドをご覧ください。<br>
https://www.canva.com/design/DAFZOAnwzW8/2N0suO5sUNr08XrC237fnA/edit?utm_content=DAFZOAnwzW8&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton<br>
<br>
なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。<br>
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。<br>
<br>
ケミカンについて、オンラインで詳しくご説明することも可能です。<br>
以下の日程調整ツールでご都合の良い日時を1つお選びください。<br>
<br>
https://meeting.eeasy.jp/t-shimizu/online<br>
<br>
どうぞよろしくお願いいたします。<br>
<br>
※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
あらかじめご了承ください。<br>
<br>
===================================<br>
株式会社ケミカン<br>
〒104-0045<br>
東京都中央区築地 3-7-1<br>
<br>
会社ウェブサイト： https://goodmoneyger.com/<br>
ケミカンウェブサイト： https://sdsocr.com/<br>
お問い合わせ： sds-support@chemican.net<br>
===================================<br>
""",
        )

        db.commit()

        return JSONResponse(content={})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
