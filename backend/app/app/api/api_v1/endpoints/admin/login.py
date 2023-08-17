import traceback
from datetime import timedelta
from typing import Any

from app import crud, schemas
from app.api import deps
from app.constant.enum import RoleId
from app.core import security
from app.core.config import settings
from app.core.security import generate_jwt_token
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from fastapi import APIRouter, Body, Depends
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordRequestForm
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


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
            delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(content={"data": "不正なリクエストです"}, status_code=400)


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
