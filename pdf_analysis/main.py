import json
import os
import sys
from pathlib import Path

from fastapi import FastAPI, File, Request, UploadFile
from utils import (detect_language_and_is_text_extractable_judge,
                   make_bucket_obj)

app = FastAPI()


@app.post("/")
async def detect_language_and_is_text_extractable(request: Request):
    print(request.headers)
    resource_name = request.headers["ce-subject"].replace("objects/", "")
    bucket_name = request.headers["ce-bucket"]
    file_name = resource_name.split("/")[-1]

    bucket = make_bucket_obj(bucket_name=bucket_name)
    blob = bucket.blob(resource_name)
    source_file_path = f"/tmp/{file_name}"
    blob.download_to_filename(source_file_path)

    response = detect_language_and_is_text_extractable_judge(filepath=source_file_path)
    response["resource_name"] = resource_name
    print(response)

    return response
