#!/bin/bash
cd ..

# 環境変数を読み込む
source ./config/env.sh
source ./config/env.dev.sh

cd ../../frontend
npm run build:dev

cd ../backend/app

set -e

# Start Gunicorn
exec gunicorn --reload -k "$WORKER_CLASS" -c "$GUNICORN_CONF" "$APP_MODULE"
