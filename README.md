# ケミカン

## 開発環境
20220907現在モノレポで開発

---
## ドキュメント
機能の一覧や進捗などは[Notion](https://www.notion.so/6889b70056cc40b49610a54732f1cf8e?v=5ae2ca44102340d6b4075801899c58f3)で管理

---

## ディレクトリ構造

|  ディレクトリ  |  備考  |
| ---- | ---- |
|  /backend  |  python: FastAPIを使ったサーバーのディレクトリ  |
|  /frontend  |  Vue.jsを使ったフロントエンドのディレクトリ  |

---

## ブランチ戦略
### ブランチ命名規則

|  ブランチ名  |  備考  |
| ---- | ---- |
|  master  |  本番環境  |
|  staging  |  Staging環境  |
|  feature/**  |  新機能開発中に使うブランチ  |
|  hotfix/**  |  公開中の機能の修正用ブランチ(必ずしもバグではない)  |
|  bugfix/**  |  バグ修正用のブランチ  |
|  release/**  |  機能リリース作業をする場合のブランチ  |


### ブランチについて
- レビューをしやすくするために、できるだけ細かくブランチを切ること
- レビューやマージをするときは、rebaseをして、コミットログを綺麗にすること

### コミットログ
- できるだけ、小さくコミットしていくことを推奨
- [gitemoji](https://gitmoji.dev/)の使用を推奨。よく使うemojiは以下
  - :hammer: <新規機能などの追加>
  - :pencil2: <修正(必ずしもバグではない)>
  - :bug: <バグの修正>
  - :package: <パッケージの追加>
  - :fire: <不要なコードを削除したり、ファイルを削除>

---

## リリース(準備中)
1. `/frontend`ディレクトリに移動し、`npm run build:<buildする環境を指定>`でフロントのコードを`/frontend/dist`にビルドする
2. ルートディレクトリに戻り、gcloudコマンドでデプロイする
3. gcloudに`gcloud auth login`でログインをして、`gcloud config set project <project_name>`でデプロイ先を指定する
4. Cloud SQLが起動していることを確認

```terminal:sh
# ステージング環境(staging)へのデプロイ
cd /frontend
npm run build:stg
gcloud auth login
gcloud config set project sds-scan-stg

cd ../backend/app/scripts
./deploy.stg.sh

# 本番環境(production)へのデプロイ
cd /frontend
npm run build:prod
gcloud auth login
gcloud config set project sds-scan-stg

cd ../backend/app/scripts
./deploy.sh
```