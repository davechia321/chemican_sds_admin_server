#!/usr/bin/env python
# coding: utf-8

import json
# 自作パッケージへのPATHを通す
import os
import shutil
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile, template

import pdf2image

current_dir = os.path.join(Path().resolve())
sys.path.append(str(current_dir) + '/package')

from fastapi import UploadFile
from google.cloud import storage
from google.oauth2 import service_account
from package.google_cloud_vision import GoogleCloudVision
from package.pdf_image_extractor import PdfImageExtractor
from package.pdf_text_extractor import PdfTextExtractor
from package.tesseract_ocr import TesseractOcr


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


def detect_language_and_is_text_extractable_judge(filepath):
    print("------------------------------------")
    #PDFテキストがコピペ可能かどうか
    is_text_extractable = False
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
        # Tesseract OCR 言語判定
        # tesseract_ocr = TesseractOcr()
        # detected_language = tesseract_ocr.detect_language(filepath)
        # print('Tesseract Detected_language: ' + detected_language)
        # Cloud Vision OCR 言語判定
        google_cloud_vision = GoogleCloudVision()
        detected_language = google_cloud_vision.detect_language(filepath)
        print('Cloud Vision Detected_language: ' + detected_language)

        print('Detected_language: ' + detected_language)

    return {
        "detected_language": detected_language,
        "is_embedded": is_text_extractable
    }


def make_bucket_obj(bucket_name):
    credentials = service_account.Credentials.from_service_account_file(f'package/{os.environ["ENV"]}.json')

    client = storage.Client(
        credentials=credentials,
        project=credentials.project_id,
    )
    bucket = client.bucket(bucket_name)
    return bucket