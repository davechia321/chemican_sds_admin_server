import datetime
from io import BytesIO
from typing import Optional

import pytest
from app import crud
from app.constant.enum import SourceTypeId
from app.core.config import settings
from app.models.assistant_log import AssistantLog
from fastapi.testclient import TestClient
from openpyxl import load_workbook


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_dynamic_list_results_success_with_normal_user(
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


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_post_dynamic_list_results_success_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_admin_company,
    create_admin_user,
    normal_user_token_headers,
    create_dynamic_lists,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_list_results/{create_dynamic_lists.id}/{create_sds_second_check_done.uuid}",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200
    assert r.json()["dynamic_list_id"] == create_dynamic_lists.id
    assert r.json()["company_id"] == create_company.uuid
    assert r.json()["sds_id"] == create_sds_second_check_done.uuid
    assert r.json()["source"] == SourceTypeId.USER.value
    # cause=f"{today} {current_user.last_name} {current_user.middle_name} {current_user.first_name} 追加"
    assert r.json()["cause"] == f"2022-09-10 {create_user.last_name} {create_user.middle_name} {create_user.first_name} 追加"


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_post_dynamic_list_results_fail_with_already_dynamic_list_result(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_admin_company,
    create_admin_user,
    normal_user_token_headers,
    create_dynamic_list_results,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_list_results/{create_dynamic_list_results.dynamic_list_id}/{create_sds_second_check_done.uuid}",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_dynamic_list_results_success_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_admin_company,
    create_admin_user,
    normal_user_token_headers,
    create_dynamic_list_results,
    db,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_list_results/{create_dynamic_list_results.dynamic_list_id}/{create_sds_second_check_done.uuid}",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200
    assert r.json()["dynamic_list_id"] == create_dynamic_list_results.dynamic_list_id
    assert r.json()["company_id"] == create_company.uuid
    assert r.json()["sds_id"] == create_sds_second_check_done.uuid
    assert r.json()["source"] == SourceTypeId.USER.value
    assert r.json()["cause"] == f"-"
    
    dynamic_list_result = crud.dynamic_list_result.get_by_dynamic_list_id_and_sds_id(
        db=db,
        dynamic_list_id=create_dynamic_list_results.dynamic_list_id,
        sds_id=create_sds_second_check_done.uuid,
    )

    assert dynamic_list_result is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_delete_dynamic_list_results_fail_with_not_found_dynamic_list_result(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_admin_company,
    create_admin_user,
    normal_user_token_headers,
    create_dynamic_list_results,
    db,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_list_results/999/{create_sds_second_check_done.uuid}",
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400