# SDSスキャン(仮): サーバーサイド
## 開発手順
### 環境変数ファイル
1. `/backend/app/config`配下に`env.**<各環境ファイル>.sh`を配置
    1. env.sh: 環境毎に共通の環境変数を配置
    2. env.dev.sh: development環境用の環境変数
    3. env.test.sh: test環境用の環境変数
2. ~~`/`(プロジェクトのルートディレクトリ)に`app.stg.yaml`及び`app.yaml`を配置(準備中)~~

### 環境構築(mac)
1. `brew install postgresql`でPostgreSQLをインストールする
2. `server/config/env.dev.sh`のCHEMICAN_DB_...を参考にPostgreSQLにrootユーザーを作成する
3. Cloud SDKの[インストール](https://cloud.google.com/sdk/docs/install?hl=JA)。インストール後はgcloud、gsutil、bqがコマンドライン上で使用可能になる
4. ~~自身のアカウントがプロジェクトのプリンシパルに追加されていることを確認し、ターミナルで`gcloud auth login`コマンドを実行し、ログインする。(未整備)~~
5. ~~`gcloud config set project chemican-prod`を実行し、production環境と接続できるようにする(未整備)~~
6. ~~`gcloud config set project chemican-stg`を実行し、staging環境と接続できるようにする(未整備)~~
7. ~~`gcloud config configurations list`で、現在のプロジェクトのデプロイ先を確認可能(未整備)~~

    |NAME|IS_ACTIVE|ACCOUNT|PROJECT|COMPUTE_DEFAULT_ZONE|COMPUTE_DEFAULT_REGION|
    | ---- | ---- |---- |---- |---- |---- |
    |chemican|  True|アドレス@good-mgr.com|chemican-stg|||

8. デプロイ先を変更する場合は`gcloud config set project <プロジェクト名>`を実行する
9. [poetory](https://cocoatomo.github.io/poetry-ja/) で環境を作成しているため、以下のコマンドで仮想環境とパッケージをインストールする

```shell:sh
cd /backend/app
poetory install
poetory shell
```
10. postgresqlにappとapp_testという名称でデータベースを作成し、以下のコマンドでDBを最新の状態にする

```shell:sh
cd /backend/app/scripts
./migration.sh
```

11. 仮想環境内でDBの初期データ(スーパーユーザー)を追加するシェルスクリプトを実行

```shell:sh
cd /backend/app/scripts
./prestart.sh
```
12. フロント側のREADME.mdを参考にvueをビルドする(`npm run build:dev`)
13. サーバー起動用のシェルスクリプトを使って、ローカルサーバーを立ち上げる(http://localhost)

```shell:sh
cd /backend/app/scripts
./serve.dev.sh
```


### スタイルチェック(未実装だが、導入したい)

|  パッケージ名  |  備考  |
| ---- | ---- |
|  [flake8](https://flake8.pycqa.org/en/latest/)  |  本プロジェクトのリンターとして活用  |
|  [black](https://black.readthedocs.io/en/stable/)  |  Auto linterとして活用  |
|  [mypy](https://mypy.readthedocs.io/en/stable/)  |  変数・関数・引数の型チェックとして活用  |
|  [isort](https://pycqa.github.io/isort/)  |  importの順序をpep8に準拠させるライブラリ  |


以下VSCodeの設定をpylint(デフォルト)から変更を推奨。
```txt
Formatting: Provider -> black
Linting: Enabled -> チェックを入れる
Linting: Flake8 Enabled -> チェックを入れる
Linting: Lint On Save -> チェックを入れる
Linting: Mypy Enabled -> チェックを入れる
Linting: Pylint Enabled -> チェックを外す
Linting: Pylint Use Minimal Checkers -> チェックを外す
```

```settings.json:json

{
    "python.linting.flake8Enabled": true,
    "editor.codeActionsOnSave": {
        "source.organizeImports": true
    },
    "python.linting.mypyEnabled": true,
    "python.formatting.provider": "black",
    "python.linting.pylintEnabled": false,
    "python.linting.pylintUseMinimalCheckers": false
}

```

### テスト実行方法

1. テストのパッケージには[pytest](https://docs.pytest.org/en/latest/)を使用
2. ローカルのpostgreSQLを起動。`brew services start postgresql`等
3. `/server/config/env.sh`のDBの環境変数をローカルのPostgreSQLに接続できるように設定
4. postgreSQLに`chemican_test`のデータベースを作成しておく
5. `poetry shell`で仮想環境を起動
6. テスト起動用のシェルスクリプトを実行すると、テストが自動的に実行される
```terminal:sh
cd /backend/app/scripts
./test.sh
```

### Stripe CLIによるWebhookのローカル検証

1. Stripeは支払完了などのイベントが発生したら、ユーザーのエンドポイントにイベントを伝えることができる
2. WebhookはStripeのdashboard上で作成するが、ローカルで検証できないため、Stripe CLIが提供しているWebhookのトリガーを使用する
3. イベントのトリガー一覧: <https://stripe.com/docs/cli/trigger>

```sh
# stripe cliにログイン
stripe login
# stripeのダッシュボードに移動し、開発者→APIキー→WEBHOOKのテストキーを取得する

# stripe loginをしている状態でリッスン
# localhost/api/v1/をprefixにつけ忘れるとイベントをリッスンできないので注意！
# stripe listen --forward-to <トリガー発火後にRequestを飛ばすURL>
stripe listen --forward-to localhost/api/v1/api_url

# 別のタブで以下のコマンドを起動
# stripe trigger <トリガー>
stripe trigger payment_intent.succeeded

### リリース手順

ルートディレクトリのREADME.mdを参照。

---

## データベース
データベースの管理には[alembic](https://alembic.sqlalchemy.org/en/latest/)を使用している。
### テーブル命名規則
- テーブル名は単数系を使う(user, company)
- スネークケースを使う(m_plan)
### DBのアップグレード
1. マイグレーションファイル作成用のシェルスクリプトを実行
```terminal:sh
cd /backend/app/scripts
./generateMigrationFile.sh "add_some_comment_for_file_name"
# 例: ./generateMigrationFile.sh "add_user_table"
```
2. マイグレーションを実行し、最新のスキーマにDBを更新
```terminal:sh
cd /backend/app/scripts
./migrate.sh
```

### DBのダウングレード
1. migration.shの`alembic upgrade head`をコメントアウト、`alembic downgrade -1`をコメントインする
2. migrate.shを実行
```terminal:sh
cd /backend/app/scripts
./migrate.sh
```