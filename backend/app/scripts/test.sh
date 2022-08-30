#!/usr/bin/env bash
cd ..

# 環境変数を読み込む
source ./config/env.sh
source ./config/env.test.sh

cd ../app/app

set -e
set -x

python tests_pre_start.py

pytest --cov=app --cov-report=term-missing tests "${@}"
