from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.core.config import settings
from app.tests.constant.sds import sds_data


def test_upload_sds_demo_success(
    client: TestClient,
    teardown_before_test,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/sdses/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )
    resData = r.json()

    assert r.status_code == 200
    assert resData["data"] == sds_data


def test_upload_sds_demo_fail_with_request_error_at_sds_scan_api(
    client: TestClient,
    teardown_before_test,
    mock_get_scan_data_bad_request,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/sdses/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )

    assert r.status_code == 400


def test_upload_sds_demo_fail_with_request_error_at_storage_api(
    client: TestClient,
    teardown_before_test,
    mock_get_scan_data,
    mock_google_storage_upload_fail,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/sdses/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )

    assert r.status_code == 400


def test_upload_sds_demo_success_maximum_size(
    client: TestClient,
    teardown_before_test,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/10m.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/sdses/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )
    resData = r.json()

    assert r.status_code == 200
    assert resData["data"] == sds_data


def test_upload_sds_demo_fail_over_maximum_size(
    client: TestClient,
    teardown_before_test,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/10_1m.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/sdses/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )

    assert r.status_code == 400
