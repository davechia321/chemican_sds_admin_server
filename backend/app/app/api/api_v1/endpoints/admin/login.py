from datetime import timedelta, datetime
from typing import Any

from pydantic import BaseModel
import requests

from app import crud, schemas
from app.api import deps
from app.constant.constant import ACCESS_TOKEN_EXPIRE_MINUTES
from app.constant.enum import RoleId, UsedTokenType
from app.core.config import settings
from app.core.security import generate_jwt_token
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

        # 発行済のアクティベーション用トークンを削除してから再発行
        crud.used_user_token.delete_activation_token_by_user_id(db=db, user_id=user.uuid)
        activation_token = generate_jwt_token(
            db=db,
            user_uuid=user.uuid,
            company_id=user.company_id,
            delta=timedelta(hours=24),
            used_token_type=UsedTokenType.ACTIVATION.value
        )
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
お問い合わせ： https://chemican.com/ja/contact<br>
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
