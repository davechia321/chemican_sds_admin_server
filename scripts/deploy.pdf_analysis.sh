#!/bin/bash
gcloud auth login
gcloud config set project sds-scan

cp -r ./backend/app/app ./pdf_analysis

cd pdf_analysis

gcloud builds submit --tag gcr.io/sds-scan/pdf_analysis
# regionは27（us-central1）を選ぶ
gcloud run deploy --image=gcr.io/sds-scan/pdf_analysis