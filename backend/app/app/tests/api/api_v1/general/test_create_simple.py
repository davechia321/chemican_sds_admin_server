import datetime
from io import BytesIO
from typing import Optional
from zipfile import ZipFile

import pytest
from app import crud
from app.core.config import settings
from app.models.assistant_log import AssistantLog
from fastapi.testclient import TestClient
from openpyxl import load_workbook


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_export_create_simple_files_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done2,
    normal_user_token_headers,
    teardown
) -> None:

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/create_simple/{create_sds_second_check_done2.uuid}",
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200
    # Zipファイルが返ってくることを確認
    assert "application/zip" in r.headers["Content-Type"]
    # Zipファイルを解凍して、xlsmファイルが含まれるか確認
    zip_file = BytesIO(r.content)
    file_name = "50-00-0_test.xlsm"
    with ZipFile(zip_file) as zip:
        assert file_name in zip.namelist()

    # Zipファイルの中の、Excelファイルの内容を確認
    with ZipFile(zip_file) as zip:
        with zip.open(file_name) as excel_file:
            workbook = load_workbook(excel_file)
            worksheet = workbook["リスクアセスメントシート"]
            assert worksheet["D12"].value == "50-00-0"


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_export_create_simple_files_fail(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done2,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    teardown
) -> None:
    
        r = client.get(
            f"{settings.API_SERVER_PATH_PREFIX}/create_simple/{create_sds_second_check_done2.uuid}",
            headers=other_company_user_token_headers,
        )
    
        assert r.status_code == 403