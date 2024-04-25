# ケミカン

## 開発環境

20220907 現在モノレポで開発

---

## ドキュメント

機能の一覧や進捗などは[Notion](https://www.notion.so/6889b70056cc40b49610a54732f1cf8e?v=5ae2ca44102340d6b4075801899c58f3)で管理

---

## ディレクトリ構造

| ディレクトリ | 備考                                           |
| ------------ | ---------------------------------------------- |
| /backend     | python: FastAPI を使ったサーバーのディレクトリ |
| /frontend    | Vue.js を使ったフロントエンドのディレクトリ    |

---

## ブランチ戦略

### ブランチ命名規則

| ブランチ名   | 備考                                               |
| ------------ | -------------------------------------------------- |
| master       | 本番環境                                           |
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

1. ルートディレクトリに戻り、gcloud コマンドでデプロイする
2. gcloud に`gcloud auth login`でログインをして、`gcloud config set project <project_name>`でデプロイ先を指定する
3. Cloud SQL が起動していることを確認

### ステージング環境へデプロイ

#### 自動デプロイの方法（推奨）
masterブランチに変更をマージすることで自動でデプロイが行われる。
バックエンドのデプロイ前にはテストが実行され、テストに失敗するとデプロイは中断される。
デプロイ開始と終了時には自動的にSLACKのengineeringチャンネルに通知が送られる。
詳しくは[github workflow](https://github.com/GoodMoneyger/sds_scan/blob/master/.github/workflows/deploy_staging.yml)を参照

#### 手動デプロイの方法
リポジトリのルートで以下のコマンドを実行
```terminal:sh
bash scripts/deploy.stg.sh
```
Google Cloud SDKへログインしていない場合は、ログインを促されるので承認。
デプロイ完了したら、以下のアドレスでステージングにアクセスできる
※IPアドレスでアクセス制限がかかっているため、ケミカンのVPNを経由してアクセスすること。

https://stg.chemican.com/#/login

フロントエンドのみをデプロイしたい場合は以下を実行する。

```terminal:sh
bash scripts/deploy.frontend.sh stg
```
stgをprodに変更すれば、本番環境にフロントエンドのみデプロイできる

同様に、バックエンドのみをデプロイしたい場合は以下を実行する。

```terminal:sh
bash scripts/deploy.backend.sh stg
```
stgをprodに変更すれば、本番環境にバックエンドエンドのみデプロイできる


### 本番環境(production)へのデプロイ

#### 自動デプロイの方法（推奨）
masterブランチでリリースタグを作成することで、自動でデプロイが行われる。
バックエンドのデプロイ前にはテストが実行され、テストに失敗するとデプロイは中断される。
デプロイ開始と終了時には自動的にSLACKのengineeringチャンネルに通知が送られる。
詳しくは[github workflow](https://github.com/GoodMoneyger/sds_scan/blob/master/.github/workflows/deploy_production.yml)を参照

#### 手動デプロイの方法（緊急対応時）

以下のコマンドでデプロイし、その後の流れはステージング環境と同様
```terminal:sh
bash scripts/deploy.prod.sh
```

### デプロイ後の確認
ステージングや本番環境へデプロイ後に実行ログを確認したい場合は以下を参照する

**Frontend**
[Firebase](https://console.firebase.google.com/u/0/project/sds-ocr/overview?hl=ja)

　ロールバックしたい場合はHostingからリリース履歴をたどって、以下の画面から行う
 ![スクリーンショット 2023-04-08 16 39 20](https://user-images.githubusercontent.com/6913669/230709967-fe9e42c2-21c8-4300-8e29-37d46caa8ecc.png)

**Backend**
[Cloud
Run](https://console.cloud.google.com/run?referrer=search&project=sds-scan&authuser=0)

ロールバックしたい場合はrevisionからトラフィックの管理で、過去のバージョンに100%のトラフィックを送る
![スクリーンショット 2023-04-08 16 39 11](https://user-images.githubusercontent.com/6913669/230710063-33d2bfc1-d4ce-49b3-b96b-934df9ed410a.png)
