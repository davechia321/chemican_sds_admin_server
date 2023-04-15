#!/usr/bin/env bash
cd ..

# 環境変数を読み込む
source ./config/load_env.sh
source ./config/load_env_test.sh

set -e
set -x

# Let the DB start
poetry run python app/backend_pre_start.py

# Run migrations
poetry run alembic upgrade head

# Create initial data in DB
poetry run python app/initial_data.py

poetry run pytest -s --cov=app --cov-report=term-missing app/tests/api/api_v1/general/test_utils.py "${@}"