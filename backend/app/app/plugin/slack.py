import json

import requests


def sendSlackNotification(url: str, text: str) -> requests.models.Response:
    res = requests.post(url, data=json.dumps({"text": text, "mrkdwn": True}),)
    return res
