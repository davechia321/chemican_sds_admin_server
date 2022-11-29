from typing import Any

import requests
from fastapi import APIRouter, Body, HTTPException
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse

from app import schemas
from app.constant.enum import PlanId
from app.core.config import settings
from app.plugin.aws import send_email
from app.plugin.slack import sendSlackNotification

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
            text=f"サービス資料の問い合わせがありました\n企業名: {company_name}\n氏名: {user_name}\nEmail: {email}\n連絡先: {phone}",  # noqa
        )
        file: bytes = open("app/asset/overview.pdf", "rb").read()
        send_email(
            toList=[email],
            subject=f"[ケミカンSDS-OCR]資料の送付 - {user_name}様",
            files=[{"data": file, "name": "overview.pdf"}],
            content=f"""
{user_name}様

お世話になります。
ケミカンSDS-OCRです。

ケミカンSDS-OCRに興味を持っていただき、大変ありがとうございます。
ケミカンSDS-OCRの資料を送付いたしますので、ご査収ください。

ケミカンSDS-OCRは、SDSをアップロードするだけで、AI-OCRが自動でスキャンしデータ化するサービスです。
下記URLから会員登録するとお使いいただけます。


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
◆◇ケミカンSDS-OCRへの登録手順◇◆
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
登録から使用までは簡単3ステップ!!
1. https://sdsocr.com/#/signup にアクセス
2. 登録フォームに入力して、「登録してSDS OCRを無料で使う」をクリック
3. 登録後、すぐにSDS-OCRを使用することができます！（無料プランは上限10件のみ）

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

株式会社Good Moneyger： https://goodmoneyger.com/
ケミカンSDS-OCR： https://sdsocr.com/
お問い合わせ先：support@sdsocr.com

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

===================================
株式会社Good Moneyger（グッドマネージャー）
〒104-0045
東京都中央区築地 3-7-1
===================================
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


@router.post("/quotation", response_model=schemas.Msg, status_code=201)
def post_quotation(
    user_name: str = Body(..., min_length=1),
    company_name: str = Body(..., min_length=1),
    email: str = Body(..., min_length=1),
    phone: str = Body(..., min_length=1),
    plan_id: int = Body(...),
) -> Any:
    """
    Form:
        user_name(str): お問い合わせした人の名前
        company_name(str): お問い合わせした企業の名前
        email(str): お問い合わせした人のemailアドレス
        phone(str): お問い合わせした人の電話番号
        plan_id(int): 見積のプラン(1000, 2000, 3000)

    Returns: None
    """

    try:
        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_INQUIRY,
            text=f"見積書の問い合わせがありました\n企業名: {company_name}\n氏名: {user_name}\nEmail: {email}\n連絡先: {phone}\nプラン: {PlanId(plan_id).to_string()}",  # noqa
        )

        # Google Driveに保存している見積書のSpread SheetをPDFとしてダウンロード
        response = requests.get(PlanId(plan_id).to_quotation(), stream=True)

        # リクエストが成功
        send_email(
            toList=[email],
            subject=f"[ケミカンチェック]お見積書の送付 - {user_name}様",
            files=[{"data": response.content, "name": "overview.pdf"}],
            content=f"""
{user_name}様

お世話になります。
ケミカンSDS-OCRに興味を持っていただき、大変ありがとうございます。

見積書を送付いたしますので、ご査収ください。

ケミカンSDS-OCRは、無料でトライアル利用ができます。
トライアルでは、SDSを10ファイルまで無料でスキャンすることができます。
ぜひご利用ください。

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
◆◇ケミカンSDS-OCRへの登録手順◇◆
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
登録から使用までは簡単3ステップ!!
1. https://sdsocr.com/#/signup にアクセス
2. 登録フォームに入力して、「登録してSDS OCRを無料で使う」をクリック
3. 登録後、すぐにSDS-OCRを使用することができます！（無料プランは上限10件のみ）

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

株式会社Good Moneyger： https://goodmoneyger.com/
ケミカンSDS-OCR： https://sdsocr.com/
お問い合わせ先：support@sdsocr.com

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

===================================
株式会社Good Moneyger（グッドマネージャー）
〒104-0045
東京都中央区築地 3-7-1
===================================""",
        )

        res = jsonable_encoder({"message": "success"})
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
