#!/bin/bash

echo "Project IDを設定しています..."
# 現在認証されているアカウントを取得
account=$(gcloud auth list --format="value(account)" --filter=status:ACTIVE)

if [ -z "$account" ]; then
  # 環境変数の取得のためにGoogle Cloudにログインする
  gcloud auth login
fi
gcloud config set project sds-ocr

# 環境変数の読み込み
echo "環境変数を読み込んでいます..."
source scripts/load_frontend_env.sh
if [ "$1" = "prod" ]; then
  source scripts/load_frontend_env_prod.sh
elif [ "$1" = "stg" ]; then
  source scripts/load_frontend_env_stg.sh
else
  echo "第一引数にはprodかstgを指定してください"
  exit 1
fi

# ビルド前にdistのクリア
echo "フロントエンドをビルドしています..."
cd frontend
if [ -d "dist" ]; then
  rm -rf dist
fi
mkdir dist
chmod +x dist

# ビルド&デプロイ
export NODE_OPTIONS=--openssl-legacy-provider

# NODE_OPTIONSの設定が受け入れられるかどうかをチェック
node -e "" &> /dev/null
if [ $? -ne 0 ]; then
  echo "Error: Invalid NODE_OPTIONS"
  echo "Node.jsのバージョンが間違っている可能性があります。"
  echo "nvm use v18.14.0を実行してみてください。"
  exit 1
fi

set -e
# 現在のOSを取得
os=$(uname)
# 本番環境へのデプロイ
if [ "$1" = "prod" ]; then
  npm run build:prod
  
  echo "フロントエンドを本番環境へデプロイしています..."
  revision=`date +"%Y%m%d%I%M%S"`
  # OSによってsedコマンドを出し分け
  if [ "$os" = "Darwin" ]; then
    # macOS (Darwin) の場合
    sed -E -i '' "s/g_revision *= *'0'/g_revision='$revision'/g" ./dist/index.html
  else
    # それ以外（主にLinux）の場合
    sed -E -i "s/g_revision *= *'0'/g_revision='$revision'/g" ./dist/index.html
  fi
  echo "{\"revision\": \"$revision\"}" > ./dist/revision.json
  
  firebase deploy --project=sds-ocr --only hosting:sds-ocr,functions
  echo "フロントエンドが本番環境へデプロイされました"
# ステージング環境へのデプロイ
elif [ "$1" = "stg" ]; then
  npm run build:stg
  
  echo "フロントエンドをステージング環境へデプロイしています..."
  revision=`date +"%Y%m%d%I%M%S"`
  # OSによってsedコマンドを出し分け
  if [ "$os" = "Darwin" ]; then
    # macOS (Darwin) の場合
    sed -E -i '' "s/g_revision *= *'0'/g_revision='$revision'/g" ./functions/dist/index.html
  else
    # それ以外（主にLinux）の場合
    sed -E -i "s/g_revision *= *'0'/g_revision='$revision'/g" ./functions/dist/index.html
  fi
  echo "{\"revision\": \"$revision\"}" > ./functions/dist/revision.json
  
  firebase deploy --project=sds-ocr --only hosting:stg-sds-ocr,functions
  echo "フロントエンドがステージング環境へデプロイされました"
fi
cd ../
