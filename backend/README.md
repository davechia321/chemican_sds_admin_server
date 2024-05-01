# SDS スキャン(仮): サーバーサイド

## バージョン

| パッケージ名 | バージョン |
| ------------ | ---------- |
| Python       | 3.9.7      |
| Postgresql   | 14.9       |

## ステータスコード

ステータスコードは[Mdn Web Docs](https://developer.mozilla.org/ja/docs/Web/HTTP/Status#%E6%88%90%E5%8A%9F%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9)を参考に以下の規則で可能な限り実装する。

| ステータスコード | Content                | 内容                                                                                     |
| ---------------- | ---------------------- | ---------------------------------------------------------------------------------------- |
| 200              | OK                     | リクエストの成功。基本的にはこちら                                                       |
| 201              | Created                | DB にデータを挿入する処理(Create)が成功した時                                            |
| 202              | Accepted               | 未定義。SDS スキャンの非同期処理のリクエストの時に使うかも                               |
| 204              | No Content             | PUT などで DB が更新されて、フロントのデータの更新が必要な時など                         |
| 400              | Bad Request            | 基本的なエラー                                                                           |
| 401              | Unauthorized           | ログインが必要な処理に対して発生。未ログイン時にこのエラーを発生させる                   |
| 403              | Forbidden              | Admin 専用の API など、ログイン済みでも一般ユーザーには使えない API を使おうとした時など |
| 404              | Not Found              | API 自体が存在しない時                                                                   |
| 415              | Unsupported Media Type | 送信した SDS が.pdf でないなど、ファイル形式が合わない時                                 |

### スタイルチェック

| パッケージ名                                     | 備考                                               |
| ------------------------------------------------ | -------------------------------------------------- |
| [flake8](https://flake8.pycqa.org/en/latest/)    | 本プロジェクトのリンターとして活用                 |
| [black](https://black.readthedocs.io/en/stable/) | Auto linter として活用                             |
| [mypy](https://mypy.readthedocs.io/en/stable/)   | 変数・関数・引数の型チェックとして活用(まだ未活用) |
| [isort](https://pycqa.github.io/isort/)          | import の順序を pep8 に準拠させるライブラリ        |

/.vscode/settings.json に vscode のリンターの設定を記述。black や isort を使う場合はシェルスクリプトを実行することで自動チェックが可能

```terminal:sh
cd /backend/app/scripts
./lint.sh
```

### テスト実行方法

1. テストのパッケージには[pytest](https://docs.pytest.org/en/latest/)を使用
2. ローカルの postgreSQL を起動。`brew services start postgresql`等
3. `.test-db.env`の DB の環境変数をローカルの PostgreSQL に接続できるように設定
4. postgreSQL に`app_test`のデータベースを作成しておく
5. `poetry shell`で仮想環境を起動
6. テスト起動用のシェルスクリプトを実行すると、テストが自動的に実行される

```terminal:sh
cd /backend/app/scripts
./test.sh
```

### Stripe CLI による Webhook のローカル検証

1. Stripe は支払完了などのイベントが発生したら、ユーザーのエンドポイントにイベントを伝えることができる
2. Webhook は Stripe の dashboard 上で作成するが、ローカルで検証できないため、Stripe CLI が提供している Webhook のトリガーを使用する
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
