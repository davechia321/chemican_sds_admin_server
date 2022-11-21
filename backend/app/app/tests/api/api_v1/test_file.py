import json

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.constant.enum import StatusId
from app.core.config import settings
from app.crud import crud_file
from app.tests.constant.sds import sds_data
from app.tests.constant.seed import customer_company_file_whole_text


def test_update_file_from_cloud_functions_success(
    client: TestClient,
    create_company,
    create_user,
    create_file_analisys_completed,
    db: Session,
    teardown,
) -> None:
    data = {
        "result": json.dumps(sds_data),
        "status_id": 20000,
        "whole_text": customer_company_file_whole_text,
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/files/{create_file_analisys_completed.uuid}/cloud-functions",  # noqa
        data=data,
    )
    updated_file = crud_file.file.get_file(
        db=db, uuid=create_file_analisys_completed.uuid
    )

    assert r.status_code == 200

    assert updated_file.uuid == create_file_analisys_completed.uuid
    assert updated_file.name == create_file_analisys_completed.name
    assert updated_file.timestamp == create_file_analisys_completed.timestamp
    assert updated_file.published_at == create_file_analisys_completed.published_at
    assert updated_file.company_id == create_file_analisys_completed.company_id
    assert updated_file.user_id == create_file_analisys_completed.user_id
    # status_idはPRCESSEDに変更されているはず
    assert updated_file.status_id == StatusId.PROCESSED
    assert updated_file.deleted_at == create_file_analisys_completed.deleted_at
    assert updated_file.country == create_file_analisys_completed.country
    assert updated_file.note == create_file_analisys_completed.note

    assert updated_file.sds.uuid == create_file_analisys_completed.sds.uuid
    assert updated_file.sds.company_id == create_file_analisys_completed.sds.company_id
    assert updated_file.sds.file_id == create_file_analisys_completed.sds.file_id
    # sds_dataに変更されているはず
    assert updated_file.sds.data == {
        "section1": [
            {
                "1": {
                    "text": "",
                    "label": "1_Manufacturer_Supplier_name",
                    "section": 1,
                    "bbox": [0, 0, 0, 0],
                },
                "2": {
                    "label": "2_Manufacturer_Supplier_address",
                    "text": "5289 Spring Grove Avenue Cincinnati, Ohio 45217-1087 USA",
                    "char_range": [
                        0.36409805646908827,
                        0.47186812969169234,
                        0.5571625404108584,
                        0.48493485498909994,
                    ],
                    "section": 1,
                },
                "3": {
                    "text": "",
                    "label": "3_Manufacturer_Supplier_phone_number",
                    "section": 1,
                    "bbox": [0, 0, 0, 0],
                },
            },
            {
                "1": {
                    "text": "",
                    "label": "1_Manufacturer_Supplier_name",
                    "section": 1,
                    "bbox": [0, 0, 0, 0],
                },
                "2": {
                    "label": "2_Manufacturer_Supplier_address",
                    "text": "Ivorydale",
                    "char_range": [
                        0.3734758913127425,
                        0.45880140439428463,
                        0.3734758913127425,
                        0.45880140439428463,
                    ],
                    "section": 1,
                },
                "3": {
                    "text": "",
                    "label": "3_Manufacturer_Supplier_phone_number",
                    "section": 1,
                    "bbox": [0, 0, 0, 0],
                },
            },
        ],
        "section2": {
            "22": {
                "text": "",
                "section": 2,
                "bbox": [
                    0.9033208610185612,
                    0.05197806310172037,
                    0.9033208610185612,
                    0.05197806310172037,
                ],
                "page": 1,
                "label": "22_Update_date",
            }
        },
        "section3": [
            {
                "9": {
                    "label": "9_Chemical_name",
                    "text": "",
                    "char_range": [
                        1.2587003770217398,
                        1.4100694945364287,
                        1.2587003770217398,
                        1.4100694945364287,
                    ],
                    "section": 3,
                },
                "10": {
                    "text": "",
                    "label": "10_CSCL_number",
                    "section": 3,
                    "bbox": [0, 0, 0, 0],
                },
                "11": {
                    "text": "",
                    "label": "11_CAS_number",
                    "section": 3,
                    "bbox": [0, 0, 0, 0],
                },
                "12": {
                    "label": "12_Content_percentage",
                    "text": "15 - 20",
                    "char_range": [
                        1.8535832423789829,
                        1.4100694945364287,
                        1.8829725178238612,
                        1.4100694945364287,
                    ],
                    "section": 3,
                },
            },
            {
                "9": {
                    "label": "9_Chemical_name",
                    "text": "C10-16-alkyldimethyl -",
                    "char_range": [
                        1.2628691305522044,
                        1.43809665333141,
                        1.425521152471405,
                        1.43809665333141,
                    ],
                    "section": 3,
                },
                "10": {
                    "text": "",
                    "label": "10_CSCL_number",
                    "section": 3,
                    "bbox": [0, 0, 0, 0],
                },
                "11": {
                    "text": "",
                    "label": "11_CAS_number",
                    "section": 3,
                    "bbox": [0, 0, 0, 0],
                },
                "12": {
                    "text": "",
                    "label": "12_Content_percentage",
                    "section": 3,
                    "bbox": [0, 0, 0, 0],
                },
            },
        ],
        "section9": {
            "19": {
                "text": "liquid",
                "section": 9,
                "bbox": [
                    0.36082278980928306,
                    0.5632088979085283,
                    0.36082278980928306,
                    0.5632088979085283,
                ],
                "page": 3,
                "label": "19_Appearance_or_Physical_condition",
            }
        },
    }
    assert updated_file.sds.deleted_at == create_file_analisys_completed.sds.deleted_at
    assert updated_file.sds.whole_text == customer_company_file_whole_text
    assert (
        updated_file.sds.company_name == create_file_analisys_completed.sds.company_name
    )


def test_update_file_from_cloud_functions_fail_wrong_uuid(
    client: TestClient,
    create_company,
    create_user,
    create_file_analisys_completed,
    db: Session,
    teardown,
) -> None:
    data = {
        "result": json.dumps(sds_data),
        "status_id": 20000,
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/files/wrong-uuid/cloud-functions",  # noqa
        data=data,
    )

    assert r.status_code == 400


def test_update_file_from_cloud_functions_fail_wrong_data_format(
    client: TestClient,
    create_company,
    create_user,
    create_file_analisys_completed,
    db: Session,
    teardown,
) -> None:
    data = {
        "result": "this is not json dumps string",
        "status_id": 20000,
    }

    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/files/{create_file_analisys_completed.uuid}/cloud-functions",  # noqa
        data=data,
    )

    assert r.status_code == 400


def test_upload_sds_demo_success(
    client: TestClient,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/files/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )
    resData = r.json()

    assert r.status_code == 200
    assert resData["data"] == sds_data


def test_upload_sds_demo_fail_with_request_error_at_sds_scan_api(
    client: TestClient,
    mock_get_scan_data_bad_request,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/files/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )

    assert r.status_code == 400


def test_upload_sds_demo_fail_with_request_error_at_storage_api(
    client: TestClient,
    mock_get_scan_data,
    mock_google_storage_upload_fail,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/test.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/files/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )

    assert r.status_code == 400


def test_upload_sds_demo_success_maximum_size(
    client: TestClient,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/5m.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/files/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )
    resData = r.json()

    assert r.status_code == 200
    assert resData["data"] == sds_data


def test_upload_sds_demo_fail_over_maximum_size(
    client: TestClient,
    mock_get_scan_data,
    mock_google_storage_upload_success,
    db: Session,
    teardown,
) -> None:
    with open("app/tests/files/5_1m.pdf", "rb") as f:
        r = client.post(
            f"{settings.API_SERVER_PATH_PREFIX}/files/demo",  # noqa
            files={"file": ("test.pdf", f, "application/pdf")},
        )

    assert r.status_code == 400
