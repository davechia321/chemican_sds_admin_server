from typing import Any

from fastapi import APIRouter, Body, HTTPException
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse

from app import schemas
from app.core.config import settings
from app.plugin.slack import sendSlackNotification
from app.plugin.aws import send_email

router = APIRouter()


@router.post("/inquiry", response_model=schemas.Msg, status_code=201)
def send_document(
    user_name: str = Body(..., min_length=1),
    company_name: str = Body(..., min_length=1),
    email: str = Body(..., min_length=1),
    phone: str = Body(..., min_length=1),
) -> Any:
    """
    Form:
        user_name(str): お問い合わせした人の名前
        company_name(str): お問い合わせした企業の名前
        email(str): お問い合わせした人のemailアドレス
        phone(str): お問い合わせした人の電話番号

    Returns: メール送信の結果
    """

    try:
        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_INQUIRY,
            text=f"サービス資料の問い合わせがありました\n企業名: {company_name}\n氏名: {user_name}\nEmail: {email}\n連絡先: {phone}",
        )
        file: bytes = open("app/asset/overview.pdf", "rb").read()
        send_email(
            toList=[email],
            subject="【ケミカンSDS-OCR】資料請求の御礼",
            files=[{"data": file, "name": "overview.pdf"}],
            content=f"""
{company_name}
{user_name}様

この度はケミカンSDS-OCRでの資料請求ありがとうございました。

本メールにケミカンSDS-OCRの資料を添付しておりますので、ご確認ください。

※このメッセージは、ケミカンSDS-OCRで資料請求して頂いた方へ送信しております。
　心当たりのない場合はお手数ですがsupport@sdsocr.comまでご連絡頂きますようお願い致します。

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
◆◇ケミカンSDS-OCRへの登録手順◇◆
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
登録~使用までは簡単3Step!!
1. https://sdsocr.com/signupにアクセス
2. 登録フォームに入力して、「登録してSDS OCRを無料で使う」をクリック
3. 登録後、すぐさまSDS-OCRを使用することができます！（無料プランは上限10件のみ）

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

株式会社Good Moneyger： https://goodmoneyger.com/
ケミカンSDS-OCR： https://sdsocr.com/
お問い合わせ先：support@sdsocr.com

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
            """,
        )

        res = jsonable_encoder({"message": "success"})
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
