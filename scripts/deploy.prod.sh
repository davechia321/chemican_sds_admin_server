#!/bin/bash
cd frontend
npm run build:prod

firebase login
firebase deploy --project=sds-ocr --only hosting:sds-ocr

gcloud auth login
gcloud config set project sds-scan

cd ../backend/app

gcloud builds submit --tag gcr.io/sds-scan/prod-sds-ocr
# regionは28（us-central1）を選ぶ
gcloud run deploy --image=gcr.io/sds-scan/prod-sds-ocr