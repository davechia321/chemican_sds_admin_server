import base64
from io import BytesIO
import os
import requests

import functions_framework
from google.cloud import storage


# Triggered by a change in a storage bucket
@functions_framework.cloud_event
def sds_scan(cloud_event):
    """Triggered by a change to a Cloud Storage bucket.
    Args:
         cloud_event (dict): アップロードされたファイルの情報

    Returns: None

    Note:
        cloud_eventにはファイルの実態(bytes)は無いので、cloud storage APIでデータを取得する必要がある
        最終的にスキャンデータのJSONをSDS-OCRのAPIに飛ばして、DBに保存する
    """
    try:
        data = cloud_event.data
        bucket = data["bucket"]
        filepath = data["name"]
        metadata = data["metadata"]
        file_uuid = metadata["file_uuid"]

        scanApiUrl = os.environ.get("SDS_SCAN_URL", "")
        serviceUrl = (
            f"{os.environ.get('DOMAIN_URL')}/api/v1/files/{file_uuid}/cloud-functions"
        )

        # クライアントをインスタンス化
        client = storage.Client()
        # バケットを取得
        bucket = client.get_bucket(bucket)
        # BLOB（Binary Large OBject）を構成
        blob = bucket.blob(filepath)

        with BytesIO() as stream:
            client.download_blob_to_file(blob, stream)

            response = requests.post(
                scanApiUrl,
                headers={},
                json={"data": base64.b64encode(stream.getvalue()).decode("ascii")},
            )
            if response.status_code != 200:

                response = requests.put(
                    serviceUrl,
                    data={"result": None, "status_id": 20000, "whole_text": ""},
                )

                raise Exception(response.status_code, "SDS SCAN API", scanApiUrl)

        response = requests.put(
            serviceUrl,
            data={"result": response.content, "status_id": 20000, "whole_text": ""},
        )
        if response.status_code != 200:
            raise Exception(response.status_code, "CHEMICAN SDS SCAN", serviceUrl)

    except Exception as e:
        status_code, api, error_url = e.args

        print("status code: ", status_code)
        print("api: ", api)
        print("url: ", error_url)

        raise Exception(e)
