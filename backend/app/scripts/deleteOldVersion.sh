#!/bin/bash

PROJECT=sds-scan
SERVICE=stg # stg(ステージング環境) or default(本番環境)
REMAIN_VERSION=20 # 最新のバージョンから数えてREMAIN_VERSIONだけ残して、それより古いものは削除する

cd ..

# GCP APP ENGINEにアップロードしているバージョン一覧を表示
gcloud app versions list

# PROJECTで指定したプロジェクト、SERVICEで指定した環境のバージョンを降順でソート
VERSIONS=$(gcloud app versions list --project "$PROJECT" --service "$SERVICE" --sort-by '~version' --format 'value(version.id)' | sort -r)
COUNT=0
for VERSION in $VERSIONS
do
    ((COUNT++))
    if [ $COUNT -gt "$REMAIN_VERSION" ]
    then
      echo "DELETE : $VERSION ($PROJECT : $SERVICE)"
      gcloud app versions delete "$VERSION" --project "$PROJECT" --service "$SERVICE" -q
    else
      echo "REMAIN : $VERSION ($PROJECT : $SERVICE)"
    fi
done