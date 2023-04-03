#!/bin/bash
cd ..

# app engineはpipでパッケージ管理をしているので、poetry→pipへの変換が必要
poetry export -f requirements.txt --without-hashes --output ./requirements.txt

gcloud auth login
gcloud config set project sds-scan

gcloud builds submit --tag gcr.io/sds-scan/prod-sds-ocr
# regionは29（us-central1）を選ぶ
gcloud run deploy --image=gcr.io/sds-scan/prod-sds-ocr