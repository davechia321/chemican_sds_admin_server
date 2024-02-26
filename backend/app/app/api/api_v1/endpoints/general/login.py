import os
import traceback
from datetime import datetime, timedelta
from typing import Any

import requests
from app import crud, schemas
from app.api import deps
from app.constant.constant import LIMITED_LOGIN_WEEKS
from app.constant.regex import PASSWORD_PATTERN
from app.core import security
from app.core.config import settings
from app.core.security import generate_jwt_token, get_password_hash, verify_jwt_token
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from app.plugin.hubspot import api_search_contact_by_email
from app.plugin.slack import sendSlackNotification
from fastapi import APIRouter, Body, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.security import (
    HTTPAuthorizationCredentials,
    HTTPBearer,
    OAuth2PasswordRequestForm,
)
from jose import jwt
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session
from dotenv import load_dotenv

load_dotenv("backend/app/.dev.env")

router = APIRouter()
cloud_logger = CloudLogger()


class ActivationRemindEmail(schemas.base.BaseModel):
    data: str


class DeleteExpiredUnactivatedUsers(schemas.base.BaseModel):
    data: str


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
            return JSONResponse(
                status_code=400,
                content={
                    "detail": "ログインに失敗しました。メールアドレスまたはパスワードを再度ご確認ください。",
                },
            )
        elif not user.is_active and (
            datetime.now() - user.created_at > timedelta(weeks=LIMITED_LOGIN_WEEKS)
        ):
            return JSONResponse(
                status_code=400,
                content={
                    "detail": "アカウント登録が未完了であるためログインができません。「[ケミカン]アカウントの登録完了をお願いします」というメールを開き、アカウント登録を完了してください。"
                },
            )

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


@router.post("/login/okta", response_model=schemas.OktaToken)
def okta_login_approve(
    db: Session = Depends(deps.get_db),
    form_data: OAuth2PasswordRequestForm = Depends(),
) -> Any:
    try:
        okta_login_url = os.environ.get("OKTA_LOGIN_URL") + "/api/v1/authn"

        username = form_data.username
        password = form_data.password

        if not username or not password:
            return JSONResponse(
                status_code=400, content="Username or password not provided."
            )

        payload = {
            "username": username,
            "password": password,
        }

        response = requests.post(okta_login_url, json=payload)
        response.raise_for_status()
        response_json = response.json()
        stateToken = response_json.get("stateToken")
        factors = response_json.get("_embedded", {}).get("factors", [{}])
        factorId = factors[0].get("id", "")

        payload = {"stateToken": stateToken}

        okta_prompt_url = (
            f"{os.environ.get('OKTA_LOGIN_URL')}/api/v1/authn/factors/{factorId}/verify"
        )

        response = requests.post(okta_prompt_url, json=payload)

        return {
            "state_token": stateToken,
            "factor_id": factorId,
            "token_type": "bearer",
        }
    except requests.RequestException:
        # Log the request exception here
        return JSONResponse(status_code=500, content="Error communicating with Okta.")


@router.post("/login/okta/approve", response_model=schemas.OktaApprove)
def okta_access_token(
    db: Session = Depends(deps.get_db),
    form_data: OAuth2PasswordRequestForm = Depends(),
) -> Any:
    try:
        state_token = form_data.username
        factorId = form_data.password

        payload = {"stateToken": state_token}

        okta_prompt_url = (
            f"{os.environ.get('OKTA_LOGIN_URL')}/api/v1/authn/factors/{factorId}/verify"
        )

        response = requests.post(okta_prompt_url, json=payload)

        response.raise_for_status()
        response_json = response.json()
        okta_login = response_json.get("status")

        return {
            "okta_login": okta_login,
        }
    except requests.RequestException:
        # Log the request exception here
        return JSONResponse(status_code=500, content="Error communicating with Okta.")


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
            delta=timedelta(days=0, hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS),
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

        elif not user.is_active and (
            datetime.now() - user.created_at > timedelta(weeks=LIMITED_LOGIN_WEEKS)
        ):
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
{user.last_name}様<br>
<br>
お世話になります。<br>
この度はケミカンにご登録いただきありがとうございます。<br>
以下のURLをクリックして、登録の完了をお願いいたします。<br>
<br>
{settings.ORIGIN_URL}/#/signup/activation?token={activation_token}<br>
<br>
URLの有効期限は24時間です。<br>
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

        db.commit()

        return JSONResponse(content={})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.post("/activation/reminder", response_model=ActivationRemindEmail)
def activation_remind_email(
    *,
    authorization: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
    db: Session = Depends(deps.get_db),
) -> Any:
    try:
        access_payload = {
            "token_type": "access_token",
            "project": os.environ["PROJECT_NAME"],
        }
        access_token = jwt.encode(
            access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
        )

        if authorization.credentials != access_token:
            return JSONResponse(content={"data": "トークン不一致です"}, status_code=401)

        days = int(LIMITED_LOGIN_WEEKS * 7 / 2)
        remaining_days = int(LIMITED_LOGIN_WEEKS * 7 - days)
        users = crud.user.get_inactive_users_of_exact_age(db, days=days)

        count = 0

        for user in users:
            activation_token = generate_jwt_token(
                uuid=user.uuid, delta=timedelta(hours=24)
            )
            send_email(
                toList=[user.email],
                subject=f"[ケミカン]アカウントの登録完了をお願いします - {user.last_name}様",
                mime_type="html",
                content=f"""
{user.last_name}様<br>
<br>
お世話になります。<br>
この度はケミカンにご登録いただきありがとうございます。<br>
以下のURLをクリックして、登録の完了をお願いいたします。<br>
あと{remaining_days}日以内に完了しない場合、ログインができなくなります。
<br>
{settings.ORIGIN_URL}/#/signup/activation?token={activation_token}<br>
<br>
URLの有効期限は24時間です。<br>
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
===================================<br>""",
            )
            count += 1

        return JSONResponse(content={"data": f"{count}件のメールを送信しました"})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.post(
    "/delete/expired_unactivated_users", response_model=DeleteExpiredUnactivatedUsers
)
def delete_expired_unactivated_users(
    *,
    authorization: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
    db: Session = Depends(deps.get_db),
) -> Any:
    try:
        access_payload = {
            "token_type": "access_token",
            "project": os.environ["PROJECT_NAME"],
        }
        access_token = jwt.encode(
            access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
        )

        if authorization.credentials != access_token:
            return JSONResponse(content={"data": "トークン不一致です"}, status_code=401)

        days = LIMITED_LOGIN_WEEKS * 7
        users = crud.user.get_inactive_users_older_than(db, days=days)

        count = 0

        for user in users:
            crud.user.delete(db, email=user.email)

            send_email(
                toList=[user.email],
                subject=f"[ケミカン]アカウントを削除しました - {user.last_name}様",
                mime_type="html",
                content=f"""
{user.last_name}様<br>
<br>
お世話になります。<br>
この度はケミカンにご登録いただきありがとうございました。<br>
{days}日以内に登録が完了しなかったため、アカウントを削除いたしました。<br>
<br>
再度ご利用いただく場合は、ご自身で登録された場合は、以下のURLから新規登録してください。<br>
ご招待を受けて登録された場合は、招待者へ再度招待頂く様にご依頼ください。<br>
{settings.ORIGIN_URL}/#/signup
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
===================================<br>""",
            )
            db.commit()
            count += 1

        return JSONResponse(content={"data": f"{count}件のユーザーを削除しました"})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
