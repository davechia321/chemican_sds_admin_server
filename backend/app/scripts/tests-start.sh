#! /usr/bin/env bash
set -e
cd ..

# 環境変数を読み込む
source ./config/env.sh
source ./config/env.test.sh

cd ./app
python tests_pre_start.py

bash ../scripts/test.sh "$@"
