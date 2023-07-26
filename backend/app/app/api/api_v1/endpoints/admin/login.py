import traceback
from datetime import timedelta
from typing import Any

from fastapi import APIRouter, Body, Depends
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordRequestForm
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.enum import RoleId
from app.core import security
from app.core.config import settings
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from app.core.security import generate_jwt_token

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
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

        db.commit()

        return {
            "access_token": security.create_access_token(
                user.uuid, expires_delta=access_token_expires
            ),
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

        activation_token = generate_jwt_token(email=email, delta=timedelta(hours=24))
        send_email(
            toList=[email],
            subject=f"[ケミカン]アクティベーションを完了してください - {user.last_name}様",
            mime_type="html",
            content=f"""
{user.last_name}様<br>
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

        return JSONResponse(content={})

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
