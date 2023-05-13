#!/usr/bin/env bash
cd ..

# 環境変数を読み込む
source ./config/load_env.sh
source ./config/load_env_test.sh

set -e
set -x

# pytest実行
poetry run pytest -s --cov=app --cov-report=term-missing app/tests "${@}"
