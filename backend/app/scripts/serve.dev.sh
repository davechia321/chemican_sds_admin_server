#!/bin/bash
cd ..

# 環境変数を読み込む
source ./config/env.sh
source ./config/env.dev.sh

set -e

exec uvicorn app.main:app --reload
