#!/bin/bash
set -e

# 第1引数を変数に格納
NAME=$1

if [ -z "$NAME" ]; then
    echo "名前の引数が必要です。"
    exit 1
fi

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

gcloud builds submit --tag gcr.io/sds-scan/${NAME}-sds-ocr
echo "backendをステージング環境にデプロイしています"
gcloud run deploy ${NAME}-sds-ocr --image=gcr.io/sds-scan/${NAME}-sds-ocr --region us-central1 --platform managed
echo "backendがステージング環境にデプロイされました"
LATEST_REVISION=$(gcloud run services list --platform managed --region us-central1 --format="value(status.latestCreatedRevisionName)" --filter="metadata.name=${NAME}-sds-ocr")
gcloud run services update-traffic ${NAME}-sds-ocr --platform managed --region us-central1 --to-revisions=${LATEST_REVISION}=100
echo "トラフィックを最新版のrevisionに向けました"

cd ../../
