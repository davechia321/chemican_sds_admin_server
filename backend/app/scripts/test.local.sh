#!/usr/bin/env bash
cd ..

# 環境変数を読み込む
source .test-db.env

set -e
set -x

# pytest実行
poetry run pytest -n 4 -s --cov=app --cov-report=term-missing app/tests "${@}"
