import traceback
from datetime import timedelta
from typing import Any

from fastapi import APIRouter, Body, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordRequestForm
from pydantic.networks import EmailStr
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.core import security
from app.core.config import settings
from app.constant.regex import PASSWORD_PATTERN
from app.core.security import get_password_hash
from app.plugin.aws import send_email
from app.utils import generate_jwt_token, verify_jwt_token
from app.plugin.cloud_logger import CloudLogger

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
        elif not user.is_active:
            return JSONResponse(status_code=400, content={
                "detail": "ログインに失敗しました。メールアドレスまたはパスワードを再度ご確認ください。",
            })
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
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.post("/login/test-token", response_model=schemas.User)
def test_token(
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Test access token
    """
    return current_user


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
            email=email,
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
パスワード変更画面は<a href="{settings.ORIGIN_URL}/#/reset-password?token={password_reset_token}">こちら</a>です。<br>
<br>
-----<br>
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
        email = decrypted_token["sub"]
        user = crud.user.get_by_email(db, email=email)
        if not user:
            return JSONResponse(
                status_code=404,
                content="The user with this username does not exist in the system.",
            )

        elif not user.is_active:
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
