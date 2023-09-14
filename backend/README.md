# SDSスキャン(仮): サーバーサイド

## ステータスコード
ステータスコードは[Mdn Web Docs](https://developer.mozilla.org/ja/docs/Web/HTTP/Status#%E6%88%90%E5%8A%9F%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9)を参考に以下の規則で可能な限り実装する。


|  ステータスコード  | Content  | 内容  |
| ---- | ---- | ---- |
| 200 | OK |リクエストの成功。基本的にはこちら |
| 201 | Created |DBにデータを挿入する処理(Create)が成功した時 |
| 202 | Accepted |未定義。SDSスキャンの非同期処理のリクエストの時に使うかも |
| 204 | No Content | PUTなどでDBが更新されて、フロントのデータの更新が必要な時など |
| 400 | Bad Request |基本的なエラー |
| 401 | Unauthorized |ログインが必要な処理に対して発生。未ログイン時にこのエラーを発生させる |
| 403 | Forbidden | Admin専用のAPIなど、ログイン済みでも一般ユーザーには使えないAPIを使おうとした時など |
| 404 | Not Found | API自体が存在しない時 |
| 415 | Unsupported Media Type | 送信したSDSが.pdfでないなど、ファイル形式が合わない時 |

## 開発手順
### 環境変数ファイル
1. `/backend/app/`配下に`.dev.env`と`.test-db.env`を配置
    1. .dev.env: 開発環境で使う環境変数
    2. .test-db.env: ローカルでのpytest実行に使われるDB接続情報
環境変数として設定するべき項目は`.dev.env.sample`と`.test-db.env.sample`を参照

### 環境構築(mac)
1. `brew install postgresql`でPostgreSQLをインストールする
2. PostgreSQLにrootユーザーを作成する
3. Cloud SDKの[インストール](https://cloud.google.com/sdk/docs/install?hl=JA)。インストール後はgcloud、gsutil、bqがコマンドライン上で使用可能になる
4. 自身のアカウントがプロジェクトのプリンシパルに追加されていることを確認し、ターミナルで`gcloud auth login`コマンドを実行し、ログインする。
5. `gcloud config set project sds-scan`を実行し、production環境と接続できるようにする
7. `gcloud config configurations list`で、現在のプロジェクトのデプロイ先を確認可能
8. デプロイ先を変更する場合は`gcloud config set project <プロジェクト名>`を実行する
9. [poetry](https://cocoatomo.github.io/poetry-ja/) で環境を作成しているため、以下のコマンドで仮想環境とパッケージをインストールする

```shell:sh
cd /backend/app
poetry install
```
ここでローカルのPythonのバージョンがpyproject.tomlと揃っていない場合はエラーが発生する。
その場合はpyenvでローカルのPythonのバージョンを揃える。
Pythonのバージョンは3.9系で、仮想環境のバージョンしていは以下のようにして行う。

```
pyenv install 3.9.x
poetry env use /path/to/python3.9
poetry install
```


```shell:sh
poetry shell
```
10. postgresqlにappとapp_testという名称でデータベースを作成し、以下のコマンドでDBを最新の状態にする

```shell:sh
cd /backend/app/scripts
./migration.sh dev upgrade
./migration.sh test upgrade
```
このとき、Pythonの実行パスが/backend/appになっていないとエラーが発生する。
その場合は、以下のようにしてPYTHONPATHを設定する。

```shell:sh
cd /backend/app
export PYTHONPATH=$PWD
```
その後、migration.shを再実行する。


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

14. サーバーを立ち上げた状態で、以下のコマンドを実行しローカルでの表示確認を行う。

```shell:sh
cd /frontend
npm run serve
```
実行後にlocalhost:8080で表示確認する。

### スタイルチェック

|  パッケージ名  |  備考  |
| ---- | ---- |
|  [flake8](https://flake8.pycqa.org/en/latest/)  |  本プロジェクトのリンターとして活用  |
|  [black](https://black.readthedocs.io/en/stable/)  |  Auto linterとして活用  |
|  [mypy](https://mypy.readthedocs.io/en/stable/)  |  変数・関数・引数の型チェックとして活用(まだ未活用)  |
|  [isort](https://pycqa.github.io/isort/)  |  importの順序をpep8に準拠させるライブラリ  |

/.vscode/settings.jsonにvscodeのリンターの設定を記述。blackやisortを使う場合はシェルスクリプトを実行することで自動チェックが可能
```terminal:sh
cd /backend/app/scripts
./lint.sh
```

### テスト実行方法

1. テストのパッケージには[pytest](https://docs.pytest.org/en/latest/)を使用
2. ローカルのpostgreSQLを起動。`brew services start postgresql`等
3. `.test-db.env`のDBの環境変数をローカルのPostgreSQLに接続できるように設定
4. postgreSQLに`app_test`のデータベースを作成しておく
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
```

### リリース手順

ルートディレクトリの[README.md](/README.md)を参照。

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
#### 開発環境へのマイグレーション実行方法
migration.shの実行時の第一引数に実行先(devかtest), 第二引数にupgradeかdowngradeを指定

devにupgradeを適用する例
```terminal:sh
cd /backend/app/scripts
./migration.sh dev upgrade
```
警告文が表示されるので、適用する場合はyesと答える.
upgrade時にはdb-backupフォルダに自動でバックアップファイルが作成される

#### ステージング、本番環境へのマイグレーション実行方法
※stagingやproductionのDBに対してマイグレーションを実行する場合はCloud SQL Proxyを起動する必要がある。
Cloud SQL Proxyの起動前にローカルのPostgresSQLを一旦停止してから、以下のコマンドを実行する。
```
cloud_sql_proxy -instances=sds-scan:us-central1:sds-scan=tcp:5432
```
そして、cloud_sql_migration.shを実行する。
実行時の第一引数に実行先(stgかprod), 第二引数にupgradeかdowngradeを指定

productionにdowngradeを適用する例
```terminal:sh
cd /backend/app/scripts
./cloud_sql_migration.sh prod downgrade
```

Cloud SQLのバックアップも自動で作成される
