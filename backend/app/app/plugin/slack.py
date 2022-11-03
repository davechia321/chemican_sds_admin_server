import json

import requests


def sendSlackNotification(url: str, text: str) -> None:
    requests.post(
        url,
        data=json.dumps({"text": text, "mrkdwn": True}),
    )
