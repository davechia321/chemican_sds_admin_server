from fastapi import FastAPI, File, UploadFile, Request
from utils import detect_language_and_is_text_extractable_judge
import os
import sys
from pathlib import Path

ENV = os.getenv("ENV")

if ENV  == "dev":
    sys.path.append("../backend/app/")
else:
    current_dir = os.path.join(Path().resolve())
    sys.path.append(str(current_dir) + '/app')

#from app import models
from db.session import SessionLocal

app = FastAPI()


@app.post("/")
async def detect_language_and_is_text_extractable(request: Request):
    print(request.headers)

    resource_name = request.headers["ce-subject"]
    bucket_name = request.headers["ce-bucket"]
    json_open = open(f'serviceAccount/{ENV}.json', 'r')
    service_account_info = json.load(json_open)

    bucket = make_bucket_obj(bucket_name=bucket_name, service_account_info=service_account_info)
    blob = bucket.blob(resource_name)
    source_file_name = f"/tmp/{resource_name}"
    blob.download_to_filename(source_file_name)
    db = SessionLocal()
    
    response = detect_language_and_is_text_extractable_judge(file=file)
    return response
