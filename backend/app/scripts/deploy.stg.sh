#!/bin/bash
cd ..

# app engineはpipでパッケージ管理をしているので、poetry→pipへの変換が必要
poetry export -f requirements.txt --without-hashes --output ./requirements.txt

gcloud app deploy app.stg.yaml
