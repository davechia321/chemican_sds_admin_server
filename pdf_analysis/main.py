import json
import os
import sys
from pathlib import Path
from fastapi.responses import JSONResponse

current_dir = os.path.join(Path().resolve())
sys.path.append(str(current_dir) + "/package")

from cloud_logger import CloudLogger
from fastapi import FastAPI, File, Request, UploadFile, HTTPException
from utils import detect_language_and_is_text_extractable_judge, make_bucket_obj

from google.oauth2 import service_account
from google.auth.transport.requests import Request as GoogleRequest
from jose import jwt

import requests


app = FastAPI()
cloud_logger = CloudLogger()


@app.post("/")
async def detect_language_and_is_text_extractable(request: Request):
    try:
        event = await request.json()
        resource_name = event["name"]
        bucket_name = event["bucket"]
        file_name = os.path.basename(resource_name)

        bucket = make_bucket_obj(bucket_name=bucket_name)
        blob = bucket.blob(resource_name)
        source_file_path = f"/tmp/{file_name}"
        blob.download_to_filename(source_file_path)

        detected = detect_language_and_is_text_extractable_judge(
            filepath=source_file_path
        )
        detected["resource_name"] = resource_name

        access_payload = {
            "token_type": "access_token",
            "project": os.environ["PROJECT_NAME"],
        }
        access_token = jwt.encode(
            access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
        )

        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json",
        }

        response = requests.post(os.environ["API_URL"], headers=headers, json=detected)
        return detected

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(
            status_code=200,
            content=f"Error occurred: {str(e)}",
        )
