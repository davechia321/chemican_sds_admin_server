# ケミカン

## 開発環境

20240501現在 役割ごとにリポジトリを分割して開発中

|役割|URL|ホスティングマシン|
|-|-|-|
|管理画面用サーバー|https://github.com/GoodMoneyger/sds_scan_admin_server|Cloud Run|
|管理画面用フロントエンド|https://github.com/GoodMoneyger/sds_scan_admin_frontend|Netlify|
|顧客画面用サーバー|https://github.com/GoodMoneyger/sds_scan_general_server|Cloud Run|
|顧客画面用フロントエンド|https://github.com/GoodMoneyger/sds_scan_general_frontend|Netlify|
|データベース管理|https://github.com/GoodMoneyger/sds_scan_database|Cloud SQL|
|エクスポート用サーバー|https://github.com/GoodMoneyger/sds_scan_export|Cloud Run|
|SDSからデータを抽出するAIサーバー|https://github.com/GoodMoneyger/sds_scan_pdf_analysis|Cloud Run Jobs|
|直近アップロードされたSDSをピックアップするサーバー|https://github.com/GoodMoneyger/sds_scan_pdf_analysis_handler|Cloud Run Jobs|
|大量アップロードをするサーバー|https://github.com/GoodMoneyger/sds_scan_bulk_pdf_upload|Cloud Run|
|LP|https://github.com/GoodMoneyger/chemican_lp|Netlify|


---

## ドキュメント

機能の一覧や進捗などは[Github](https://github.com/orgs/GoodMoneyger/projects)で管理

---

## ディレクトリ構造

| ディレクトリ | 備考                                           |
| ------------ | ---------------------------------------------- |
| /backend     | python: FastAPI を使ったサーバーのディレクトリ |
| /frontend    | Vue.js を使ったフロントエンドのディレクトリ    |
| /sds_scan_database    | データベースのリポジトリ(git submoduleの参照)。ファイル自体はgit管理しておらず、commit idの参照のみをgit管理している    |

---

## 開発手順

### 環境構築(mac)

1. `/backend/app/`配下に`.dev.env`と`.test-db.env`を配置

|ファイル名||
|-|-|
|.dev.env| 開発環境で使う環境変数|
|.test-db.env| ローカルでの pytest 実行に使われる DB 接続情報|

環境変数として設定するべき項目は`.dev.env.sample`と`.test-db.env.sample`を参照

2. `brew install postgresql`で PostgreSQL をインストールする
3. PostgreSQL に root ユーザーを作成する
4. Cloud SDK の[インストール](https://cloud.google.com/sdk/docs/install?hl=JA)。インストール後は gcloud、gsutil、bq がコマンドライン上で使用可能になる
5. 自身のアカウントがプロジェクトのプリンシパルに追加されていることを確認し、ターミナルで`gcloud auth login`コマンドを実行し、ログインする。
6. `gcloud config set project sds-scan`を実行し、production 環境と接続できるようにする
7. `gcloud config configurations list`で、現在のプロジェクトのデプロイ先を確認可能
8. デプロイ先を変更する場合は`gcloud config set project <プロジェクト名>`を実行する
9. [poetry](https://cocoatomo.github.io/poetry-ja/) で環境を作成しているため、以下のコマンドで仮想環境とパッケージをインストールする

```shell:sh
cd backend/app
poetry config --local virtualenvs.in-project true
poetry install
poetry shell
```

ここでローカルの Python のバージョンが pyproject.toml と揃っていない場合はエラーが発生する。
その場合は pyenv でローカルの Python のバージョンを揃える。
Python のバージョンは 3.9 系で、仮想環境のバージョンしていは以下のようにして行う。

```
pyenv install 3.9.x
poetry env use /path/to/python3.9
poetry install
poetry shell
```

10. [sds_scan_databaseのリポジトリ](https://github.com/GoodMoneyger/sds_scan_database)を参考に、データベースを作成する
11. submoduleをupdateする
```shell:sh
cd sds_scan_database
git submodule sync --recursive
git submodule update --init --force --recursive
```
12. 仮想環境内で DB の初期データ(スーパーユーザー)を追加するシェルスクリプトを実行

```shell:sh
cd backend/app/scripts
./prestart.sh
```

13. フロント側の README.md を参考に vue をビルドする(`npm run build:dev`)
14. サーバー起動用のシェルスクリプトを使って、ローカルサーバーを立ち上げる(http://localhost)

```shell:sh
cd backend/app/scripts
./serve.dev.sh
```

### 分散トレーシング

分散トレーシングを手元で確認したい場合、以下のようにします。

+ jeargerを起動する `docker compose -f compose-dev.yaml up jaeger`
+ 環境変数 `OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317` を設定します
  + 必要に応じて、以下の環境変数を追加する
    + OTEL_SERVICE_NAME=sds-admin-local
    + OTEL_RESOURCE_ATTRIBUTES=gcp.project_id=sds-scan,deployment.environment.name=local
    + OTEL_TRACES_SAMPLER=parentbased_traceidratio
    + OTEL_TRACES_SAMPLER_ARG=1
+ main.py から、 setup_tracingを呼び出す箇所で if文を一時的に削除します
+ appを起動します

http://localhost:16686/ で確認できます。

## ブランチ戦略

### ブランチ命名規則

| ブランチ名   | 備考                                               |
| ------------ | -------------------------------------------------- |
| main       | 本番環境                                           |
| staging      | Staging 環境                                       |
| feature/\*\* | 新機能開発中に使うブランチ                         |
| hotfix/\*\*  | 公開中の機能の修正用ブランチ(必ずしもバグではない) |
| bugfix/\*\*  | バグ修正用のブランチ                               |
| release/\*\* | 機能リリース作業をする場合のブランチ               |

### ブランチについて

- レビューをしやすくするために、できるだけ細かくブランチを切ること
- レビューやマージをするときは、rebase をして、コミットログを綺麗にすること

### コミットログ

- できるだけ、小さくコミットしていくことを推奨
- [gitemoji](https://gitmoji.dev/)の使用を推奨。よく使う emoji は以下
  - :hammer: <新規機能などの追加>
  - :pencil2: <修正(必ずしもバグではない)>
  - :bug: <バグの修正>
  - :package: <パッケージの追加>
  - :fire: <不要なコードを削除したり、ファイルを削除>

---

## リリース
Github Actionsによるデプロイと手動デプロイがあるが、基本はGithub Actionsによるデプロイを実施すること

## Staging環境
### Github Actions
1. `git tag release-stg-yyyymmdd`
2. `git push origin release-stg-yyyymmdd`でGithub Actionsが実行されて、staging環境にデプロイされる
### 手動
1. `./scripts/deploy.stg.sh`

## 本番環境(production)
### Github Actions
1. `git tag release-prod-yyyymmdd`
2. `git push origin release-prod-yyyymmdd`でGithub Actionsが実行されて、staging環境にデプロイされる
### 手動
1. `./scripts/deploy.prod.sh`

### デプロイ後の確認
ステージングや本番環境へデプロイ後に実行ログを確認したい場合は以下を参照する

**Backend**
[Cloud
Run](https://console.cloud.google.com/run?referrer=search&project=sds-scan&authuser=0)

ロールバックしたい場合はrevisionからトラフィックの管理で、過去のバージョンに100%のトラフィックを送る
![スクリーンショット 2023-04-08 16 39 11](https://user-images.githubusercontent.com/6913669/230710063-33d2bfc1-d4ce-49b3-b96b-934df9ed410a.png)
