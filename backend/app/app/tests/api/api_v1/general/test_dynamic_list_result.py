import datetime
from io import BytesIO
from typing import Optional

import pytest
from app import crud
from app.core.config import settings
from app.models.assistant_log import AssistantLog
from fastapi.testclient import TestClient
from openpyxl import load_workbook


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_post_dynamic_list_results_success_with_admin_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_admin_user,
    normal_user_token_headers,
    create_dynamic_list_results,
    db,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_list_results/{create_dynamic_list_results.dynamic_list_id}",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200
    assert len(r.json()) == 1
    assert r.json()[0]["dynamic_list_id"] == create_dynamic_list_results.dynamic_list_id
    assert r.json()[0]["company_id"] == create_company.uuid
    assert r.json()[0]["sds_id"] == create_sds_first_check_done.uuid


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_export_dynamic_list_result_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_dynamic_list_results,
    normal_user_token_headers,
    db,
) -> None:
    dynamic_list_id = create_dynamic_list_results.dynamic_list_id

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_list_results/{dynamic_list_id}/export",
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200
    assert "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" in r.headers["Content-Type"]
    assert f"dynamic_list_result_{dynamic_list_id}.xlsx" in r.headers["Content-Disposition"]

    # Excelファイルの内容を確認
    excel_file = BytesIO(r.content)
    workbook = load_workbook(excel_file)
    worksheet = workbook.active

    # 例: シートのB2セルの値を確認
    assert worksheet["B2"].value == "test.pdf"