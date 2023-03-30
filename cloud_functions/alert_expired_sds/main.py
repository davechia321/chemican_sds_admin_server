import os
import functions_framework
import requests


@functions_framework.cloud_event
def alert_expired_sds(cloud_event):
    serviceUrl = f"{os.environ.get('DOMAIN_URL')}/api/v1/admin/sdses/expired"
    response = requests.get(serviceUrl,)
    return response
