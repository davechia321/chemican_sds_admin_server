from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import boto3

from app.core.config import settings


def send_email(
    toList: list[str],
    subject: str,
    content: str,
    ccList: list[str] = [],
    bccList: list[str] = [],
    files: list = [],
    mime_type: str = "plain",
) -> None:
    """
    Form:
        toList(list[str]): Toとして送信するアドレスのリスト
        subject(str): メールの題名
        content(str): メールの本文
        ccList(list[str]): Ccとして送信するアドレスのリスト
        bccList(list[str]): Bccとして送信するアドレスのリスト
        files(list): 添付するファイルデータ(bytes)とファイル名のリスト
            data(bytes): byteデータ
            name(bytes): ファイル名
    Returns: None

    Note:
        Cloud Storageに読み取るSDSをアップロードする(demo用フォルダに保存)
    """
    client = boto3.client(
        "ses",
        aws_access_key_id=settings.AWS_SES_ACCESS_KEY,
        aws_secret_access_key=settings.AWS_SES_SECRET_KEY,
        region_name=settings.AWS_SES_REGION,
    )

    msg = MIMEMultipart()

    msg["Subject"] = subject
    msg["From"] = f"{settings.EMAILS_FROM_NAME} <{settings.EMAILS_FROM_EMAIL}>"
    msg["To"] = ",".join(toList)
    msg["Cc"] = ",".join(ccList)
    msg["Bcc"] = ",".join(bccList)

    body_msg = MIMEText(content, mime_type)
    msg.attach(body_msg)

    for file in files:
        att = MIMEApplication(file["data"])
        att.add_header(
            "Content-Disposition", "attachment", filename=file["name"],
        )
        msg.attach(att)

    response = client.send_raw_email(
        Source=f"{settings.EMAILS_FROM_NAME} <{settings.EMAILS_FROM_EMAIL}>",
        Destinations=[*toList, *ccList, *bccList],
        RawMessage={"Data": msg.as_string()},
    )

    return response
