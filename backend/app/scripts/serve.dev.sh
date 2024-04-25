#!/bin/bash
cd ..

# 環境変数を読み込む
set -a
source .dev.env
set +a

set -e

exec uvicorn app.main:app --reload  --port 8001
