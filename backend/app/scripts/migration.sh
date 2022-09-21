#! /usr/bin/env bash
cd ..

source ./config/env.sh
source ./config/env.test.sh

# alembicのスキーマを元にデータベースを最新の状態にする
alembic upgrade head

# データベースの状態を1つ前のスキーマに戻すときはこっちをコメントイン
# alembic downgrade -1

# データベースを初期化した時にだけ使う(不要になったら削除予定)
## python app/initial_data.py