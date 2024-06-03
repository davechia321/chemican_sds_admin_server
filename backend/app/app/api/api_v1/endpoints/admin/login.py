from datetime import timedelta, datetime
from typing import Any

from pydantic import BaseModel
import requests

from app import crud, schemas
from app.api import deps
from app.constant.regex import PASSWORD_PATTERN
from app.constant.constant import ACCESS_TOKEN_EXPIRE_MINUTES
from app.constant.enum import RoleId
from app.core.config import settings
from app.core.security import generate_jwt_token, verify_jwt_token, get_password_hash
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from fastapi import APIRouter, Body, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordRequestForm
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


class OktaApprovalForm(BaseModel):
    stateToken: str
    factorId: str


@router.post("/login/access-token", response_model=schemas.Token)
def login(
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
            return JSONResponse(status_code=400, content="Incorrect email or password")
        elif not user.is_active:
            return JSONResponse(status_code=400, content="Inactive user")
        elif user.role_id < RoleId.ASSISTANT:
            return JSONResponse(status_code=403, content="Unauthorized")
        db.commit()
        access_token = generate_jwt_token(
            uuid=user.uuid,
            delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"detail": "不正なリクエストです"}, status_code=400)


@router.post("/login/okta", response_model=schemas.OktaToken)
def okta_login_approve(
    form_data: OAuth2PasswordRequestForm = Depends(),
) -> Any:
    try:
        okta_login_url = (
            settings.OKTA_LOGIN_URL + settings.OKTA_LOGIN_PATH_PREFIX + "/authn"
        )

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
            settings.OKTA_LOGIN_URL
            + settings.OKTA_LOGIN_PATH_PREFIX
            + "/authn/factors/"
            + factorId
            + "/verify"
        )

        response = requests.post(okta_prompt_url, json=payload)

        return {
            "state_token": stateToken,
            "factor_id": factorId,
            "token_type": "bearer",
        }
    except requests.RequestException:
        return JSONResponse(status_code=500, content="Error communicating with Okta.")


@router.post("/login/okta/approve", response_model=schemas.OktaApprove)
def okta_access_token(form_data: OktaApprovalForm = Body(...)) -> Any:
    try:
        stateToken = form_data.stateToken
        factorId = form_data.factorId

        payload = {"stateToken": stateToken}

        okta_prompt_url = (
            settings.OKTA_LOGIN_URL
            + settings.OKTA_LOGIN_PATH_PREFIX
            + "/authn/factors/"
            + factorId
            + "/verify"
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
        elif user.role_id < RoleId.ASSISTANT:
            return JSONResponse(status_code=403, content="Unauthorized")

        elif not user.is_active:
            return JSONResponse(status_code=400, content="Inactive user")

        password_reset_token = generate_jwt_token(
            uuid=user.uuid,
            delta=timedelta(
                days=0, hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS)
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
{settings.ADMIN_FRONTEND_URL}/#/admin/reset-password?token={password_reset_token}<br>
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
会社ウェブサイト： https://chemican.com/corporate<br>
ケミカンウェブサイト： https://chemican.com<br>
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

        elif user.role_id < RoleId.ASSISTANT:
            return JSONResponse(status_code=403, content="Unauthorized")

        elif not user.is_active:
            return JSONResponse(status_code=400, content="Inactive user")

        crud.user.update_password(
            db,
            db_obj=user,
            obj_in=schemas.user.UserUpdatePassword(
                password=new_password,
            ),
        )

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

        activation_token = generate_jwt_token(
            uuid=user.uuid, delta=timedelta(hours=24))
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
会社ウェブサイト： https://chemican.com/corporate<br>
ケミカンウェブサイト： https://chemican.com<br>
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
