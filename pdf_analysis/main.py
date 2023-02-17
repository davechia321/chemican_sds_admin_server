from fastapi import FastAPI, File, UploadFile, Request
from utils import detect_language_and_is_text_extractable_judge

if os.getenv("ENVIRONMENT") == "dev":
    import sys
    sys.path.append("../backend/app/")

from app import cruds, deps, models, schemas
from db.session import SessionLocal

app = FastAPI()


@app.post("/")
async def detect_language_and_is_text_extractable(request: Request):

    resource_name = request.headers["ce-subject"]
    bucket_name = request.headers["ce-bucket"]
    json_open = open(f'serviceAccount/{ENVIRONMENT}.json', 'r')
    service_account_info = json.load(json_open)

    bucket = make_bucket_obj(bucket_name=bucket_name, service_account_info=service_account_info)
    blob = bucket.blob(resource_name)
    source_file_name = f"/tmp/{resource_name}"
    blob.download_to_filename(source_file_name)
    db = SessionLocal()
    
    response = detect_language_and_is_text_extractable_judge(file=file)
    return response
