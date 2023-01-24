#!/bin/bash
cd ../../../frontend
npm run build:test

cd ../backend/app

# app engineはpipでパッケージ管理をしているので、poetry→pipへの変換が必要
poetry export -f requirements.txt --without-hashes --output ./requirements.txt

gcloud auth login
gcloud config set project sds-scan
gcloud app deploy app.test.yaml
