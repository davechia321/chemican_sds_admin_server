# SDS_SCAN(仮): クライアントサイド

## 開発手順

### 環境変数ファイル

1. `/frontend`配下に`.env.**<各環境ファイル>`を配置(ファイル名の先頭の.(ドット)を忘れないこと)
   1. .env: 環境毎に共通の環境変数を配置
   2. .env.development: development 環境用の環境変数
   3. .env.staging: staging 環境用の環境変数
   4. .env.production: production 環境用の環境変数

### 環境構築(mac)

1. `brew install nvm`で Node.js 管理パッケージをインストール
2. `nvm i v10.16.0`を実行し、必要な Node.js をインストールする
3. `nvm use v10.16.0`でインストールした Node.js のバージョンに変更する
4. 初回は以下のコマンドでフロントに必要なパッケージをインストールする

```sh
cd /frontend
npm install
```

5. `npm run build:dev`を使い問題なくビルドができるかを確認
6. 環境毎に以下のコマンドでビルドやサーバーを立ち上げる

```sh
# サーバーとの通信不要で開発したいとき
npm run serve:dev

# サーバーと接続しながら開発するとき(メインこっち)
npm run build:dev

# test環境へデプロイするとき
npm run build:test

# staging環境へデプロイするとき
npm run build:stg

# production環境へデプロイするとき
npm run build:prod
```

### リリース

ルートディレクトリの[README.md](/README.md)を参照。

## スタイルガイド

### 規約(整備中)

- API との通信の責務は`views/`コンポーネントが担う
- `views/`コンポーネントで要素の描画は基本行わず`components/views/`コンポーネントに任せる
- width, heigth, margin, padding 等のスタイルに関する情報は子コンポーネントは持たず親コンポーネントが指定する
- コンポーネント間で用いる型は子コンポーネントにて定義し、export する
- `<template></template>`内にロジックは記述せず、できるだけ`computed`を用いる

### ディレクトリ構成(整備中)

- `src/`
  - `components/`
    - `base/` [Base component](https://vuejs.org/v2/style-guide/#Base-component-names-strongly-recommended) に該当するコンポーネント を格納
    - `common/` 複数の views で用いられるが、Base component よりも汎用的ではない（=ドメイン情報をもつ）コンポーネント を格納
    - `single/` [Single instance](https://vuejs.org/v2/style-guide/#Single-instance-component-names-strongly-recommended) に該当するコンポーネントを格納
    - `views/` /src/views/以下のファイルコンポーネントから import されるコンポーネントを格納
  - `lib/` 汎用的な関数
    - `constructor/` 各種データの初期値を定義。値はスプレッド構文を使って、シャローコピーをする
    - `enum.ts` サービス共通の enum を定義
    - `formItem.ts` 選択フォームの値を定義
    - `rule.ts` フォームのバリデーションルールを定義
  - `plugins/` ライブラリのラッパー
  - `router/` vue router のルーティング
  - `store/` vuex
  - `interfaces/` API のリクエストボディ・レスポンスや vuex などの型を定義する
  - `views/` url と 1:1 対応するコンポーネント

### 参考

- 基本的に以下のスタイルガイドに準拠
  - [Vue Style Guide](https://vuejs.org/v2/style-guide/)
  - [Google TypeScript Style Guide](https://google.github.io/styleguide/tsguide.html)
