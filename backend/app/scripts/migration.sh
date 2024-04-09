#! /usr/bin/env bash
cd ..

echo "Project IDを設定しています..."
# 現在認証されているアカウントを取得
account=$(gcloud auth list --format="value(account)" --filter=status:ACTIVE)

if [ -z "$account" ]; then
  # 環境変数の取得のためにGoogle Cloudにログインする
  gcloud auth login
fi
gcloud config set project sds-scan

echo "環境変数を読み込んでいます..."
# 環境変数を読み込む
TIMESTAMP=$(date +%Y%m%d%H%M%S)
BACKUP_DIR="db-backup"

# マイグレーションの適用先データベースをここで設定
if [ "$1" = "dev" ]; then
    set -a
    source .dev.env
    set +a
elif [ "$1" = "test" ]; then
    source ./config/load_env.sh
    source ./config/load_env_test.sh
else
    echo "第一引数にはdevかtestを指定してください"
    exit 1
fi

# 引数に "auto" が指定されている場合、ユーザー入力をスキップ
if [ "$3" != "auto" ]; then
    # 警告文の表示
    echo "警告: $1 データベースのスキーマを変更します。"
    echo "この操作は取り消せません。続行しますか？ (yes/no)"

    # ユーザーの入力を取得
    read user_input
else
    user_input="yes"
fi

# ユーザーが 'yes' と入力した場合のみ、マイグレーションを実行
if [ "$user_input" = "yes" ]; then
    # バックアップを作成する
    set -e
    set -x
    
    echo "バックアップを作成しています..."
    # バックアップディレクトリを作成
    mkdir -p $BACKUP_DIR
    # ホストとポートを分割
    IFS=':' read -ra ADDR <<< "$SDS_SCAN_DB_HOST"
    DB_HOST=${ADDR[0]}
    DB_PORT=${ADDR[1]}
    # バックアップを作成
    PGPASSWORD=$SDS_SCAN_DB_PASSWORD pg_dump -U $SDS_SCAN_DB_USER_NAME -h $DB_HOST -p $DB_PORT -F t $SDS_SCAN_DB_DATABASE > $BACKUP_DIR/backup_$TIMESTAMP.tar

    # バックアップの作成に成功したかどうかを確認
    if [ $? -eq 0 ]; then
        echo "バックアップが作成されました: $BACKUP_DIR/backup_$TIMESTAMP.tar"
    else
        echo "バックアップの作成に失敗しました。マイグレーションを続行しないでください。"
        exit 1
    fi

    if [ "$1" = "test" ]; then
        # マイグレーションを実行する
        for i in `seq 0 3`
        do
            export SDS_SCAN_DB_DATABASE="app_test_gw${i}"
            if [ "$2" = "upgrade" ]; then
                poetry run alembic upgrade head
                echo "アップグレードが完了しました。"
            elif [ "$2" = "downgrade" ]; then
                poetry run alembic downgrade -1
                echo "ダウングレードが完了しました。"
            else
                echo "第二引数にはupgradeかdowngradeを指定してください"
                exit 1
            fi
        done
    else
        # マイグレーションを実行する
        if [ "$2" = "upgrade" ]; then
            poetry run alembic upgrade head
            echo "アップグレードが完了しました。"
        elif [ "$2" = "downgrade" ]; then
            poetry run alembic downgrade -1
            echo "ダウングレードが完了しました。"
        else
            echo "第二引数にはupgradeかdowngradeを指定してください"
            exit 1
        fi
    fi
else
    echo "操作はキャンセルされました。"
fi
