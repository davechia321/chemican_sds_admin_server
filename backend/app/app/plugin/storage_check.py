import datetime
import os
import re
import time

from app import crud, schemas
from app.core.config import settings
from app.db.session import SessionLocal
from app.plugin.aws import send_email
from app.plugin.slack import sendSlackNotification
from google.cloud import storage
from PyPDF2 import PdfReader
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker


def check_pdf_exists(blob) -> bool:
    return blob.exists()


def is_pdf_password_protected(blob) -> bool:
    temp_file_path = f"/tmp/{blob.name}"
    os.makedirs(os.path.dirname(temp_file_path), exist_ok=True)
    blob.download_to_filename(temp_file_path)

    try:
        with open(temp_file_path, "rb") as f:
            reader = PdfReader(f)
            return reader.is_encrypted
    finally:
        os.remove(temp_file_path)


def check_sds_exists_and_password_protected(sdses, company, user):
    db = SessionLocal()

    try:
        storage_client = storage.Client()
        bucket = storage_client.bucket(settings.GOOGLE_STORAGE_BUCKET)

        invalid_pdfs = []

        for sds in sdses:
            blob = bucket.blob(f"sds/{sds.company_id}/{sds.timestamp}.{sds.name}")
            if not check_pdf_exists(blob):
                invalid_pdfs.append((sds.uuid, sds.name, "正常にアップロードできませんでした"))
                continue

            if is_pdf_password_protected(blob):
                invalid_pdfs.append((sds.uuid, sds.name, "パスワード保護されています"))

        if invalid_pdfs:
            sds_uuid_list = [uuid for uuid, name, reason in invalid_pdfs]
            crud.sds.updateDeletedAtBulk(
                db=db,
                uuid_list=sds_uuid_list,
                deleted_at=datetime.datetime.now(),
            )
            db.commit()

            message = "\n".join(
                [f"{name}　{reason}" for uuid, name, reason in invalid_pdfs]
            )
            send_email(
                toList=[user.email],
                subject=f"[ケミカン]SDSアップロードエラー",
                files=[],
                content=f"""
    {user.last_name}様

    お世話になります。ケミカンです。
    下記のSDSが正常にアップロードできませんでした。
    
    対象SDS　エラー原因
    ------------------------------
    {message}
    ------------------------------

    どうぞよろしくお願いいたします。

    ※ このメールは ケミカン をご利用いただいているお客様に送信しています。
    送信専用アドレスのため、ご返信いただいてもお返事ができません。

    ご不明点があれば、下記のお問い合わせ窓口までご連絡くださいますようお願い申し上げます。

    ===================================
    株式会社ケミカン
    〒104-0045
    東京都中央区築地 3-7-1

    会社ウェブサイト： https://chemican.net/
    ケミカンウェブサイト： https://sdsocr.com/
    お問い合わせ： n-mogi.r9i@chemican.net
    ===================================
    """,
            )
            sendSlackNotification(
                url=settings.SLACK_WEBHOOK_URL_REGISTRATION,
                text=f"SDSアップロードエラー\n企業名: {company.name}\n氏名: {user.last_name + user.middle_name + user.first_name}\nEmail: {user.email}\n部署名: {user.department}\n役職: {user.position}\n電話番号: {user.phone}\n\n対象SDS　　エラー原因\n{message}",  # noqa
            )

    except Exception as e:
        db.rollback()
        raise

    finally:
        db.close()
