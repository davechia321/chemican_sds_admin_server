import os
import traceback
from datetime import datetime, timedelta
from typing import Any

from app import crud, models, schemas
from app.api import deps
from app.constant.constant import LIMITED_LOGIN_WEEKS
from app.constant.regex import PASSWORD_PATTERN
from app.core import security
from app.core.config import settings
from app.core.security import (generate_jwt_token, get_password_hash,
                               verify_jwt_token)
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from app.plugin.hubspot import api_search_contact_by_email
from app.plugin.slack import sendSlackNotification
from fastapi import APIRouter, Body, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordRequestForm
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


@router.post("/login/access-token", response_model=schemas.Token)
def login_access_token(
    db: Session = Depends(deps.get_db),
    form_data: OAuth2PasswordRequestForm = Depends(),
) -> Any:
    """
    OAuth2 compatible token login, get an access token for future requests
    """
    try:
        user = crud.user.authenticate(
            db, email=form_data.username, password=form_data.password
        )
        if not user:
            return JSONResponse(status_code=400, content={
                "detail": "ログインに失敗しました。メールアドレスまたはパスワードを再度ご確認ください。",
            })
        elif not user.is_active and (datetime.now() - user.created_at > timedelta(weeks=LIMITED_LOGIN_WEEKS)):
            return JSONResponse(status_code=400, content={"detail": "アカウント登録が未完了であるためログインができません。「[ケミカン]アカウントの登録完了をお願いします」というメールを開き、アカウント登録を完了してください。"})

        db.commit()

        access_token = generate_jwt_token(
            uuid=user.uuid,
            delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.post("/password-recovery/{email}", response_model=schemas.Msg)
def recover_password(email: str, db: Session = Depends(deps.get_db)) -> Any:
    """
    Password Recovery
    """
    try:
        user = crud.user.get_by_email(db, email=email)
        if not user:
            return JSONResponse(
                status_code=404,
                content="The user with this username does not exist in the system.",
            )
        password_reset_token = generate_jwt_token(
            uuid=user.uuid,
            delta=timedelta(days=0, hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS)
        )

        send_email(
            toList=[email],
            subject=f"[ケミカン]パスワードのリセット - {user.last_name}様",
            mime_type="html",
            content=f"""
{user.last_name}様<br>
<br>
お世話になります。ケミカンです。<br>
<br>
下記URLよりパスワードの変更を行ってください。<br>
パスワード変更画面はこちらです。<br>
{settings.ORIGIN_URL}/#/reset-password?token={password_reset_token}<br>
<br>
<br>
<br>
<br>
<br>
-----<br>
SDSのデータ化は簡単２ステップです。<br>
1. {settings.ORIGIN_URL}/#/login にログイン<br>
2. データ化したいSDSをアップロード（無料プランは上限10件）<br>
<br>
ケミカンの詳しい使い方については、<a href="https://www.canva.com/design/DAFZOAnwzW8/2N0suO5sUNr08XrC237fnA/edit?utm_content=DAFZOAnwzW8&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton">こちら</a>をご覧ください。<br>
<br>
なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。<br>
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。<br>
<br>
ケミカンについて、オンラインで詳しくご説明することも可能です。<br>
以下の日程調整ツールでご都合の良い日時を1つお選びください。<br>
<br>
https://timerex.net/s/t-shimizu_3545_314c/a9707360<br>
<br>
どうぞよろしくお願いいたします。<br>
<br>
※ このメールは ケミカン をご利用いただいているお客様に送信しています。<br>
送信専用アドレスのため、ご返信いただいてもお返事ができません。<br>
<br>
ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。<br>
<br>
===================================<br>
株式会社ケミカン<br>
〒104-0045<br>
東京都中央区築地 3-7-1<br>
<br>
会社ウェブサイト： https://chemican.net/<br>
ケミカンウェブサイト： https://sdsocr.com/<br>
お問い合わせ： n-mogi.r9i@chemican.net<br>
===================================<br>
            """,
        )

        res = jsonable_encoder({"msg": "success"})
        return JSONResponse(content=res)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.post("/reset-password/", response_model=schemas.Msg)
def reset_password(
    token: str = Body(...),
    new_password: str = Body(default="11AAaa!!", regex=PASSWORD_PATTERN),
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Reset password
    """
    try:
        decrypted_token = verify_jwt_token(token)
        if not decrypted_token:
            return JSONResponse(status_code=400, content="Invalid token")
        uuid = decrypted_token["sub"]
        user = crud.user.get_by_uuid(db, uuid=uuid)
        if not user:
            return JSONResponse(
                status_code=404,
                content="The user with this username does not exist in the system.",
            )

        elif not user.is_active and (datetime.now() - user.created_at > timedelta(weeks=LIMITED_LOGIN_WEEKS)):
            return JSONResponse(status_code=400, content="Inactive user")

        hashed_password = get_password_hash(new_password)
        user.hashed_password = hashed_password
        db.add(user)
        db.commit()

        return {"msg": "Password updated successfully"}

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
    email: EmailStr = Body(default="", embed=True),
) -> Any:
    try:
        user = crud.user.get_by_email(db, email=email)
        if not user:
            return JSONResponse(
                status_code=400,
                content="このユーザーは存在しません",
            )

        activation_token = generate_jwt_token(uuid=user.uuid, delta=timedelta(hours=24))

        send_email(
            toList=[email],
            subject=f"[ケミカン]アカウントの登録完了をお願いします - {user.last_name}様",
            mime_type="html",
            content=f"""
{user.last_name}様

お世話になります。ケミカンです。
ケミカンに興味を持っていただき、大変ありがとうございます。
概要資料を送付いたしますので、ご査収ください。

ケミカンは、無料アカウントを作成いただくと、10枚までなら無料でSDSをデータ化できます。
ぜひ無料アカウントを作成し、お試しくださいませ。

無料アカウントを作成する
{settings.ORIGIN_URL}/#/signup





-----
ケミカンの詳しい使い方については、<a href="https://www.canva.com/design/DAFZOAnwzW8/2N0suO5sUNr08XrC237fnA/edit?utm_content=DAFZOAnwzW8&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton">こちら</a>をご覧ください。

なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。

ケミカンについて、オンラインで詳しくご説明することも可能です。
以下の日程調整ツールでご都合の良い日時を1つお選びください。

https://timerex.net/s/t-shimizu_3545_314c/a9707360

どうぞよろしくお願いいたします。

※ このメールは ケミカン をご利用いただいているお客様に送信しています。
送信専用アドレスのため、ご返信いただいてもお返事ができません。

ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。

===================================
株式会社ケミカン
〒104-0045
東京都中央区築地 3-7-1

会社ウェブサイト： https://chemican.net/
ケミカンウェブサイト： https://sdsocr.com/
お問い合わせ： n-mogi.r9i@chemican.net
===================================
""",
        )

        db.commit()

        contact = api_search_contact_by_email(email)
        contact_exists = contact.total > 0

        if contact_exists:
            contact_id = contact.results[0].id
            hubspot_url = (
                f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
            )
        else:
            hubspot_url = "Error：詳細を確認してください"

        company = crud.company.get_by_uuid(db=db, uuid=user.company_id)

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
            text=f"アクティベーションリンクが再生成されました\n企業名: {company.name}\n氏名: {user.last_name + user.first_name}\nEmail: {user.email}\n部署名: {user.department}\n役職: {user.position}\n電話番号: {user.phone}\nHubspot URL: {hubspot_url}",  # noqa
        )

        return JSONResponse(content={})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
