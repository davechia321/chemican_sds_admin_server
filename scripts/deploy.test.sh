#!/bin/bash
cd frontend

rm -rf dist
mkdir dist
npm run build:test

firebase login
firebase deploy --project=sds-ocr --only hosting:test-sds-ocr,functions

gcloud auth login
gcloud config set project sds-scan

cd ../backend/app

gcloud builds submit --tag gcr.io/sds-scan/test-sds-ocr
# regionは27（us-central1）を選ぶ
gcloud run deploy --image=gcr.io/sds-scan/test-sds-ocr