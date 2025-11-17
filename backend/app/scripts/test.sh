#!/usr/bin/env bash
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
source ../config/load_env.sh
source ../config/load_env_test.sh

set -e
set -x

# pytest実行
poetry run pytest -n 4 -s --cov=app --cov-report=term-missing app/tests "${@}"
