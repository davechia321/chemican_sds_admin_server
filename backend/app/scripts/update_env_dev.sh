#!/bin/bash

# .dev.env.sample と .dev.env ファイルのパスを設定
sample_env="../.dev.env.sample"
actual_env="../.dev.env"

# .dev.env が存在しない場合は作成
if [ ! -f "$actual_env" ]; then
    touch "$actual_env"
fi

# .dev.env.sample から変数を読み込む
while IFS= read -r line
do
    # 空行やコメント行を無視
    [[ "$line" =~ ^#.*$ ]] || [[ -z "$line" ]] && continue

    # 変数名を抽出
    var_name=$(echo "$line" | cut -d '=' -f 1)

    # .dev.env から変数の値を取得
    if [ -f "$actual_env" ]; then
        var_value=$(grep "^$var_name=" "$actual_env" | cut -d '=' -f 2-)
    fi
    # 変数が未定義または空の場合、Secret Managerから値を取得
    if [ -z "$var_value" ]; then
        # Secret Managerからの値取得
        secret_value=$(gcloud secrets versions access latest --secret="DEV_$var_name" 2>/dev/null)

        # Secret Managerから値が正常に取得できたか確認
        if [ $? -eq 0 ] && [ ! -z "$secret_value" ]; then
            # .dev.env ファイルに変数を追加または更新
            if grep -q "^$var_name=" "$actual_env"; then
                escaped_secret_value=$(printf '%s\n' "$secret_value" | sed 's:[][\/.^$*]:\\&:g')
                # 既に変数が存在する場合は値を更新
                sed -i '' "s/^$var_name=.*/$var_name=$escaped_secret_value/" "$actual_env"
            else
                # 新しい変数を追加
                echo "$var_name=$secret_value" >> "$actual_env"
            fi
            echo "Updated $var_name in $actual_env."
        else
            echo "Failed to retrieve value for $var_name from Secret Manager."
        fi
    fi
done < "$sample_env"