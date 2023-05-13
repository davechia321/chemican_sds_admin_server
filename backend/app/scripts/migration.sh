#! /usr/bin/env bash
cd ..

source ./config/env.sh

# マイグレーションの適用先データベースをここで設定
#  デフォルトはapp_test
source ./config/env.test.sh
# ローカルのappデータベースに適用する場合はこっちをコメントイン
# source ./config/env.dev.sh
# ステージングのapp_stgデータベースに適用する場合はこっちをコメントイン
# source ./config/env.stg.sh
# 本番環境のappデータベースに適用する場合はこっちをコメントイン
# source ./config/env.prod.sh

# alembicのスキーマを元にデータベースを最新の状態にする
alembic upgrade head

# データベースの状態を1つ前のスキーマに戻すときはこっちをコメントイン
# alembic downgrade -1

# データベースを初期化した時にだけ使う(不要になったら削除予定)
## python app/initial_data.py
