from typing import Any

import os
import requests

from app import schemas
from app.constant.enum import PlanId
from app.core.config import settings
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from app.plugin.hubspot import api_search_contact_by_email, create_new_contact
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
            content=f"""
{last_name}様

お世話になります。ケミカンです。
ケミカンに興味を持っていただき、大変ありがとうございます。
概要資料を送付いたしますので、ご査収ください。

ケミカンは、無料アカウントを作成いただくと、2週間、10枚までなら無料でSDSをデータ化できます。
ぜひ無料アカウントを作成し、お試しくださいませ。

無料アカウントを作成する
{settings.ORIGIN_URL}/#/signup

-----
ケミカンの詳しい説明は、以下のURLの「3分でわかるケミカン」をご覧ください。
https://www.canva.com/design/DAFQ4lNQiEU/y4aELIZU2Vj1F44DS_45jg/edit?utm_content=DA[…]m_campaign=designshare&utm_medium=link2&utm_source=sharebutton

なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。

ケミカンについて、オンラインで詳しくご説明することも可能です。
以下の日程調整ツールでご都合の良い日時を1つお選びください。

https://meeting.eeasy.jp/t-shimizu/online

どうぞよろしくお願いいたします。

※ このメールは ケミカン をご利用いただいているお客様に送信しています。
送信専用アドレスのため、ご返信いただいてもお返事ができません。
あらかじめご了承ください。

===================================
株式会社ケミカン
〒104-0045
東京都中央区築地 3-7-1

会社ウェブサイト： https://goodmoneyger.com/
ケミカンウェブサイト： https://sdsocr.com/
お問い合わせ： sds-support@chemican.net
===================================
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
            content=f"""
{user_name}様

お世話になります。ケミカンです。
ケミカンに興味を持っていただき、大変ありがとうございます。
見積書を送付いたしますので、ご査収ください。

ケミカンは、無料アカウントを作成いただくと、2週間、10枚までなら無料でSDSをデータ化できます。
ぜひ無料アカウントを作成し、お試しくださいませ。

無料アカウントを作成する
{settings.ORIGIN_URL}/#/signup

-----
ケミカンの詳しい説明は、以下のURLの「3分でわかるケミカン」をご覧ください。
https://www.canva.com/design/DAFQ4lNQiEU/y4aELIZU2Vj1F44DS_45jg/edit?utm_content=DA[…]m_campaign=designshare&utm_medium=link2&utm_source=sharebutton

なお、ケミカンは、AIがスキャンしたデータを専門スタッフが最終確認しております。
そのため、データ化完了までに5～7営業日ほどかかるケースがありますので、あらかじめご了承ください。

ケミカンについて、オンラインで詳しくご説明することも可能です。
以下の日程調整ツールでご都合の良い日時を1つお選びください。

https://meeting.eeasy.jp/t-shimizu/online

どうぞよろしくお願いいたします。

※ このメールは ケミカン をご利用いただいているお客様に送信しています。
送信専用アドレスのため、ご返信いただいてもお返事ができません。
あらかじめご了承ください。

===================================
株式会社ケミカン
〒104-0045
東京都中央区築地 3-7-1

会社ウェブサイト： https://goodmoneyger.com/
ケミカンウェブサイト： https://sdsocr.com/
お問い合わせ： sds-support@chemican.net
===================================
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
