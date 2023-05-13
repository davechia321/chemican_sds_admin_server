#!/bin/bash
cd frontend

rm -rf dist
mkdir dist
npm run build:stg

revision=`date +"%Y%m%d%I%M%S"`
sed -E -i '' "s/g_revision *= *'0'/g_revision='$revision'/g" ./functions/dist/index.html
echo "{\"revision\": \"$revision\"}" > ./functions/dist/revision.json

firebase login
firebase deploy --project=sds-ocr --only hosting:stg-sds-ocr,functions

gcloud auth login
gcloud config set project sds-scan

cd ../backend/app

gcloud builds submit --tag gcr.io/sds-scan/stg-sds-ocr
# regionは29（us-central1）を選ぶ
gcloud run deploy --image=gcr.io/sds-scan/stg-sds-ocr