import os
from typing import Any

import requests
from app import schemas
from app.constant.enum import PlanId
from app.core.config import settings
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from app.plugin.hubspot import (api_search_contact_by_email,
                                api_update_contact_status, create_new_contact)
from app.plugin.slack import sendSlackNotification
from fastapi import APIRouter, Body
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic.networks import EmailStr

router = APIRouter()
cloud_logger = CloudLogger()


@router.post("/inquiry", response_model=schemas.Msg, status_code=201)
def send_document(
    first_name: str = Body(...),
    last_name: str = Body(...),
    middle_name: str = Body(...),
    department: str = Body(...),
    position: str = Body(...),
    phone: str = Body(...),
    company_name: str = Body(...),
    email: EmailStr = Body(...),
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
        contact = api_search_contact_by_email(email)
        contact_exists = contact.total > 0

        if contact_exists:
            contact_id = contact.results[0].id
            hubspot_url = (
                f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
            )
        else:
            service_name = "資料請求"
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
                # hs_lead_statusがNoneの場合のみステータスをPAPERに変更する
                if hs_lead_status is None:
                    contact = api_update_contact_status(
                        contact_id=contact_id, status="PAPER"
                    )
                hubspot_url = (
                    f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
                )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_INQUIRY,
            text=f"サービス資料の問い合わせがありました\n企業名: {company_name}\n氏名: {last_name + first_name}\nEmail: {email}\n部署名: {department}\n役職: {position}\n電話番号: {phone}\nHubspot URL: {hubspot_url}",  # noqa
        )
        file: bytes = open("app/asset/3minutes_chemican.pdf", "rb").read()
        send_email(
            toList=[email],
            subject=f"[ケミカン][概要資料]の送付 - {last_name}様",
            files=[{"data": file, "name": "3minutes_chemican.pdf"}],
            mime_type="html",
            content=f"""
{last_name}様<br>
<br>
お世話になります。ケミカンです。<br>
ケミカンに興味を持っていただき、大変ありがとうございます。<br>
概要資料を送付いたしますので、ご査収ください。<br>
<br>
ケミカンは、無料アカウントを作成いただくと、10枚までなら無料でSDSをデータ化できます。<br>
ぜひ無料アカウントを作成し、お試しくださいませ。<br>
<br>
無料アカウントを作成する<br>
{settings.ORIGIN_URL}/#/signup<br>
<br>
<br>
<br>
<br>
<br>
-----<br>
ケミカンの詳しい使い方については、<a href="https://www.canva.com/design/DAFZOAnwzW8/2N0suO5sUNr08XrC237fnA/edit?utm_content=DAFZOAnwzW8&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton">こちら</a>をご覧ください。<br>
<br>
なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。<br>
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。<br>
<br>
ケミカンについて、オンラインで詳しくご説明することも可能です。<br>
以下の日程調整ツールでご都合の良い日時を1つお選びください。<br>
<br>
（30min）<br>
https://timerex.net/s/n-mogi.r9i_465f/17d58d5a<br>
（60min）<br>
https://timerex.net/s/n-mogi.r9i_465f/21a5a557<br>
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

        res = jsonable_encoder({"message": "success"})
        return JSONResponse(content=res)

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )


@router.post("/en/inquiry", response_model=schemas.Msg, status_code=201)
def send_document(
    first_name: str = Body(...),
    last_name: str = Body(...),
    middle_name: str = Body(...),
    department: str = Body(...),
    position: str = Body(...),
    phone: str = Body(...),
    company_name: str = Body(...),
    email: EmailStr = Body(...),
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
        contact = api_search_contact_by_email(email)
        contact_exists = contact.total > 0

        if contact_exists:
            contact_id = contact.results[0].id
            hubspot_url = (
                f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
            )
        else:
            service_name = "資料請求"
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
                # hs_lead_statusがNoneの場合のみステータスをPAPERに変更する
                if hs_lead_status is None:
                    contact = api_update_contact_status(
                        contact_id=contact_id, status="PAPER"
                    )
                hubspot_url = (
                    f"https://app.hubspot.com/contacts/{os.getenv('HUBSPOT_COMPANY_ID')}/contact/{contact_id}"
                )

        sendSlackNotification(
            url=settings.SLACK_WEBHOOK_URL_INQUIRY,
            text=f"サービス資料の問い合わせがありました\n企業名: {company_name}\n氏名: {last_name + first_name}\nEmail: {email}\n部署名: {department}\n役職: {position}\n電話番号: {phone}\nHubspot URL: {hubspot_url}",  # noqa
        )
        send_email(
            toList=[email],
            subject=f"Inquiry Regarding Chemican",
            files=[],
            mime_type="html",
            content=f"""Dear {first_name}.<br>
<br>
I trust this message finds you well. <br>We recently received an inquiry through our website regarding Chemican, an AI-OCR for Safety Data Sheets. <br>I'm reaching out personally to address any queries and offer additional information.
<br>
<br>
We take great pride in our ability to ensure precise data extraction and our advantage in identifying potential regulatory violations.<br>
I would be thrilled to delve deeper into the capabilities of Chemican and provide answers to any questions you may have.<br>
To facilitate this, we can schedule a brief (15-minute) online meeting at a time that suits you. <br>Please select a suitable date and time from my Calendly.<br>
https://calendly.com/chemican_schedule/60min<br>
<br>
We eagerly anticipate the opportunity to assist you and deliver customized solutions that align with your requirements.<br>
Best regards,
<br>
<br>
---<br>
Tosh Shimizu<br>
CEO<br>
Chemican Inc.<br>
t-shimizu@chemican.net<br>
""",
        )

        res = jsonable_encoder({"message": "success"})
        return JSONResponse(content=res)

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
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
            subject=f"[ケミカンチェック][お見積書]の送付 - {user_name}様",
            files=[{"data": response.content, "name": "overview.pdf"}],
            mime_type="html",
            content=f"""
{user_name}様<br>
<br>
お世話になります。ケミカンです。<br>
ケミカンに興味を持っていただき、大変ありがとうございます。<br>
見積書を送付いたしますので、ご査収ください。<br>
<br>
ケミカンは、無料アカウントを作成いただくと、10枚までなら無料でSDSをデータ化できます。<br>
ぜひ無料アカウントを作成し、お試しくださいませ。<br>
<br>
無料アカウントを作成する<br>
{settings.ORIGIN_URL}/#/signup<br>
<br>
<br>
<br>
<br>
<br>
-----<br>
ケミカンの詳しい使い方については、<a href="https://www.canva.com/design/DAFZOAnwzW8/2N0suO5sUNr08XrC237fnA/edit?utm_content=DAFZOAnwzW8&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton">こちら</a>をご覧ください。<br>
<br>
なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。<br>
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。<br>
<br>
ケミカンについて、オンラインで詳しくご説明することも可能です。<br>
以下の日程調整ツールでご都合の良い日時を1つお選びください。<br>
<br>
（30min）<br>
https://timerex.net/s/n-mogi.r9i_465f/17d58d5a<br>
（60min）<br>
https://timerex.net/s/n-mogi.r9i_465f/21a5a557<br>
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

        res = jsonable_encoder({"message": "success"})
        return JSONResponse(content=res)

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=400,
            content="Bad Request",
        )
