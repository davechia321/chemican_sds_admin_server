#!/bin/bash
set -e

echo "Project IDを設定しています..."
# 現在認証されているアカウントを取得
account=$(gcloud auth list --format="value(account)" --filter=status:ACTIVE)

if [ -z "$account" ]; then
  # 環境変数の取得のためにGoogle Cloudにログインする
  gcloud auth login
fi
gcloud config set project sds-scan

# バックエンドのビルド
echo "backendをビルドしています..."
cd backend/app

if [ "$1" = "prod" ]; then
  gcloud builds submit --tag us-central1-docker.pkg.dev/sds-scan/cloud-run-source-deploy/prod-sds-ocr
  echo "backendを本番環境にデプロイしています"
  gcloud run deploy prod-sds-ocr --image=us-central1-docker.pkg.dev/sds-scan/cloud-run-source-deploy/prod-sds-ocr --region us-central1 --platform managed
  echo "backendが本番環境にデプロイされました"
  LATEST_REVISION=$(gcloud run services list --platform managed --region us-central1 --format="value(status.latestCreatedRevisionName)" --filter="metadata.name=prod-sds-ocr")
  gcloud run services update-traffic prod-sds-ocr --platform managed --region us-central1 --to-revisions=${LATEST_REVISION}=100
  echo "トラフィックを最新版のrevisionに向けました"
elif [ "$1" = "stg" ]; then
  gcloud builds submit --tag us-central1-docker.pkg.dev/sds-scan/cloud-run-source-deploy/stg-sds-ocr
  echo "backendをステージング環境にデプロイしています"
  gcloud run deploy stg-sds-ocr \
    --image=us-central1-docker.pkg.dev/sds-scan/cloud-run-source-deploy/stg-sds-ocr \
    --region us-central1 \
    --platform managed \
    --set-env-vars DBT_PREVIEW_CLOUD_FUNCTION_URL="https://stg-dbt-session-api-hvgre3okqq-an.a.run.app"
  echo "backendがステージング環境にデプロイされました"
  LATEST_REVISION=$(gcloud run services list --platform managed --region us-central1 --format="value(status.latestCreatedRevisionName)" --filter="metadata.name=stg-sds-ocr")
  gcloud run services update-traffic stg-sds-ocr --platform managed --region us-central1 --to-revisions=${LATEST_REVISION}=100
  echo "トラフィックを最新版のrevisionに向けました"
else
  echo "第一引数にはprodかstgを指定してください"
fi

cd ../../
