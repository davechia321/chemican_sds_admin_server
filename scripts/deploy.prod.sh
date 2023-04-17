#!/bin/bash
cd frontend
npm run build:prod

firebase login
firebase deploy --project=sds-ocr --only hosting:sds-ocr,functions

gcloud auth login
gcloud config set project sds-scan

cd ../backend/app

gcloud builds submit --tag gcr.io/sds-scan/prod-sds-ocr
# regionは29（us-central1）を選ぶ
gcloud run deploy --image=gcr.io/sds-scan/prod-sds-ocr