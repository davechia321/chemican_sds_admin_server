FROM python:3.9.16-slim
# 作業ディレクトリの作成
WORKDIR /app

# ツールをインストールする
RUN apt-get update \
  && apt-get install -y --no-install-recommends curl python3-pip \
  && rm -rf /var/lib/apt/lists/*

# Poetryをインストール
RUN curl -sSL https://install.python-poetry.org | python3 - --version 1.8.4

# パスにPoetryを追加
ENV PATH="/root/.local/bin:$PATH"

# Poetryの仮想環境をコンテナ内に作成するように設定
RUN poetry config virtualenvs.create false

# 必要なファイルをコンテナにコピー
COPY pyproject.toml poetry.lock /app/

# 依存関係をインストール
RUN poetry install

# アプリケーションファイルをコピー
COPY . /app

EXPOSE 8100
WORKDIR /app/scripts
CMD ["./serve.dev.sh"]
