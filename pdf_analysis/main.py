from fastapi import FastAPI, File, UploadFile
from utils import detect_language_and_is_text_extractable_judge

app = FastAPI()


@app.post("/")
async def detect(file: UploadFile = File(...)):
    response = detect_language_and_is_text_extractable_judge(file=file)
    return response
