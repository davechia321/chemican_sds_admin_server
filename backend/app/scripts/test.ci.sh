#!/usr/bin/env bash
cd ..

# 固定環境変数を読み込むことで、シークレット取得にかかる時間を減らす
set -a
source ./config/ci.env.sh
set +a

poetry run pytest -n ${CI_PARALLEL:-4} -s --cov=app --cov-report=term-missing app/tests
