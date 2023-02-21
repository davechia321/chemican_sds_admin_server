import json
import os
import sys
from pathlib import Path

current_dir = os.path.join(Path().resolve())
sys.path.append(str(current_dir) + "/package")

from fastapi import FastAPI, File, Request, UploadFile, HTTPException
from utils import detect_language_and_is_text_extractable_judge, make_bucket_obj

from google.oauth2 import service_account
from google.auth.transport.requests import Request as GoogleRequest
from jose import jwt

import requests


app = FastAPI()


@app.post("/")
async def detect_language_and_is_text_extractable(request: Request):
    try:
        print(request.headers)
        resource_name = request.headers["ce-subject"].replace("objects/", "")
        bucket_name = request.headers["ce-bucket"]
        file_name = resource_name.split("/")[-1]

        bucket = make_bucket_obj(bucket_name=bucket_name)
        blob = bucket.blob(resource_name)
        source_file_path = f"/tmp/{file_name}"
        blob.download_to_filename(source_file_path)

        detected = detect_language_and_is_text_extractable_judge(
            filepath=source_file_path
        )
        detected["resource_name"] = resource_name
        print(detected)

        access_payload = {"token_type": "access_token", "project": os.environ["PROJECT_NAME"]}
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
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
