
#! /usr/bin/env bash
cd ..

# 環境変数を読み込む
PROJECT_ID="sds-scan"
INSTANCE_ID="sds-scan"
source ./config/load_env.sh

# マイグレーションの適用先データベースをここで設定
if [ "$1" = "prod" ]; then
  source ./config/load_env_prod.sh
elif [ "$1" = "stg" ]; then
  source ./config/load_env_stg.sh
else
  echo "第一引数にはprodかstgを指定してください"
  exit 1
fi

# バックアップを作成する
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