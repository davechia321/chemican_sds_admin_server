import json

import requests


def sendSlackNotification(url: str, text: str) -> requests.models.Response:
    res = requests.post(url, data=json.dumps({"text": text, "mrkdwn": True}),)
    return res

def sendSuccess(url: str, text: str) -> requests.models.Response:
    atachements = {"text":text, "mrkdwn": True, "color": "good"}
    slack_message = {
        "attachments": [atachements],
    }
    res = requests.post(url, data=json.dumps(slack_message))
    return res

def sendError(url: str, text: str) -> requests.models.Response:
    atachements = {"text":text, "mrkdwn": True, "color": "danger"}
    slack_message = {
        "attachments": [atachements],
    }
    res = requests.post(url, data=json.dumps(slack_message))
    return res
