
#! /usr/bin/env bash
cd ..

echo "Project IDを設定しています..."
# 現在認証されているアカウントを取得
account=$(gcloud auth list --format="value(account)" --filter=status:ACTIVE)

if [ -z "$account" ]; then
  # 環境変数の取得のためにGoogle Cloudにログインする
  gcloud auth login
fi
gcloud config set project sds-scan

# 環境変数を読み込む
PROJECT_ID="sds-scan"
INSTANCE_ID="sds-scan"
source ./config/load_env.sh

# マイグレーションの適用先データベースをここで設定
if [ "$1" = "prod" ]; then
  source ./config/load_env_prod.sh
elif [ "$1" = "stg" ]; then
  source ./config/load_env_stg.sh
elif [ "$1" = "preview" ]; then
  source ./config/load_env_stg.sh
  echo "データベース名を入力してください:"
  read DB_NAME
  export SDS_SCAN_DB_DATABASE=$DB_NAME
  export ENV
else
  echo "第一引数にはprodかstgを指定してください"
  exit 1
fi

# バックアップを作成する
if [ "$1" = "prod" ]; then
  set -e
  set -x
  
  echo "バックアップを作成しています..."
  gcloud sql backups create --project=$PROJECT_ID --instance=$INSTANCE_ID
  
  if [ $? -eq 0 ]; then
      echo "バックアップが作成されました。"
  else
      echo "バックアップの作成に失敗しました。マイグレーションを続行しないでください。"
      exit 1
  fi
fi

# マイグレーションを実行する
if [ "$2" = "upgrade" ]; then
    poetry run alembic upgrade head
    echo "アップグレードが完了しました。"
elif [ "$2" = "downgrade" ]; then
    poetry run alembic downgrade -1
    echo "ダウングレードが完了しました。"
else
    echo "第二引数にはupgradeかdowngradeを指定してください"
    exit 1
fi