import requests

from app.core.config import settings


def get_scan_data(
    json_data,
    headers,
):
    """
    Args:
        json_data(Dict): {"data": base64.b64encode(pdf_bytes).decode("ascii")}
        headers(Dict): {}空のDict
    Returns:
        None
    """
    response = requests.post(settings.SDS_SCAN_API, headers=headers, json=json_data)

    return response
