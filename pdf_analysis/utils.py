#!/usr/bin/env python
# coding: utf-8

# 自作パッケージへのPATHを通す
import os
import sys
import pdf2image
import json
import shutil
from pathlib import Path

from tempfile import NamedTemporaryFile, template

current_dir = os.path.join(Path().resolve())
sys.path.append(str(current_dir) + '/package')

from package.pdf_text_extractor import PdfTextExtractor
from package.pdf_image_extractor import PdfImageExtractor
from package.tesseract_ocr import TesseractOcr

from google.cloud import storage
from google.oauth2 import service_account

from fastapi import UploadFile

def save_upload_file_tmp(upload_file: UploadFile) -> Path:
    try:
        tmp_dir = "/tmp"
        suffix = Path(upload_file.filename).suffix
        with NamedTemporaryFile(delete=False, suffix=suffix, dir=tmp_dir) as tmp:
            shutil.copyfileobj(upload_file.file, tmp)
            tmp_path = Path(tmp.name)
    finally:
        upload_file.file.close()
    return tmp_path


def detect_language_and_is_text_extractable_judge(file):
    print("------------------------------------")
    #PDFテキストがコピペ可能かどうか
    is_text_extractable = False
    filepath = save_upload_file_tmp(upload_file=file)
    # Text Extractorのインスタンス生成
    pdf_text_extractor = PdfTextExtractor(line_overlap=0.5, word_margin=0.1, char_margin=2, line_margin=0.2, detect_vertical=False)
    #言語判定
    detected_language = pdf_text_extractor.detect_language(filepath)
    if detected_language:
        is_text_extractable = True
        print('Detected_language: ' + detected_language)
        print('Pdf text is extractable')

    if not is_text_extractable:
        print('Pdf text is NOT extractable')
        print('OCR text detection start')
        tesseract_ocr = TesseractOcr()
        # 言語判定
        detected_language = tesseract_ocr.detect_language(filepath)
        print('Detected_language: ' + detected_language)

    return {
        "language_id": detected_language,
        "is_embedded": is_text_extractable
    }


def make_bucket_obj(bucket_name, service_account_info):
    credentials = service_account.Credentials.from_service_account_info(
        service_account_info
    )
    client = storage.Client(
        credentials=credentials,
        project=credentials.project_id,
    )
    bucket = client.bucket(bucket_name)
    return bucket