import datetime

import pytest
from app import crud
from app.constant.enum import StatusId
from app.core.config import settings
from fastapi.testclient import TestClient


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_with_sds_status_assistant_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
    supervisor_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id_list=40000",  # noqa
        headers=supervisor_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_log_cross_checks"]) == 1
    assert response["total"] == 1
    for log in response["assistant_log_cross_checks"]:
        assert log["user_id"] == create_assistant_log_cross_check.user_id
        assert log["sds_id"] == create_assistant_log_cross_check.sds_id
        assert log[
            "started_at"
        ] == create_assistant_log_cross_check.started_at.strftime("%Y-%m-%dT%H:%M:%S")
        assert log["ended_at"] is None

        assert log["sds"]["uuid"] == create_sds_analisys_assistant_done.uuid
        assert log["sds"]["name"] == create_sds_analisys_assistant_done.name
        assert log["sds"]["timestamp"] == create_sds_analisys_assistant_done.timestamp
        assert log["sds"]["company_id"] == create_sds_analisys_assistant_done.company_id
        assert log["sds"][
            "published_at"
        ] == create_sds_analisys_assistant_done.published_at.strftime("%Y-%m-%d")
        assert log["sds"]["status_id"] == create_sds_analisys_assistant_done.status_id
        assert log["sds"]["updated_by"] == create_sds_analisys_assistant_done.updated_by
        assert log["sds"]["note"] == create_sds_analisys_assistant_done.note
        assert log["sds"][
            "revised_at"
        ] == create_sds_analisys_assistant_done.revised_at.strftime("%Y-%m-%d")
        assert log["sds"]["id"] == create_sds_analisys_assistant_done.id
        assert len(log["sds"]["sds_products"]) == 0
        assert len(log["sds"]["sds_section3_list"]) == 0
        assert len(log["sds"]["sds_section9_list"]) == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_empty_with_sds_completed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
    supervisor_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id_list=60000",  # noqa
        headers=supervisor_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_log_cross_checks"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_empty_with_sds_processed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
    supervisor_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id_list=50000",  # noqa
        headers=supervisor_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_log_cross_checks"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_empty_with_sds_processing(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
    supervisor_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id_list=10000",  # noqa
        headers=supervisor_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_log_cross_checks"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_empty_with_sds_assistant_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
    supervisor_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id_list=30000",  # noqa
        headers=supervisor_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_log_cross_checks"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_empty_with_sds_analyzed(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
    supervisor_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id_list=20000",  # noqa
        headers=supervisor_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["assistant_log_cross_checks"]) == 0
    assert response["total"] == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_with_sds_fail_with_other_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_superuser,
    create_supervisor_user,
    create_supervisor_user2,
    create_assistant_log_cross_check,
    supervisor_user2_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_supervisor_user.uuid}?page=0&limit=50&status_id=20000",  # noqa
        headers=supervisor_user2_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_with_sds_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_superuser,
    create_supervisor_user,
    create_supervisor_user2,
    create_assistant_log_cross_check,
    normal_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_user.uuid}?page=0&limit=50&status_id=20000",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_log_cross_checks_with_sds_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_superuser,
    create_assistant_user,
    create_supervisor_user,
    create_assistant_log_cross_check,
    assistant_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_assistant_user.uuid}?page=0&limit=50&status_id=20000",  # noqa
        headers=assistant_user_token_headers,
    )

    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sdses_with_assistant_log_start_success_with_supervisor_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
    create_assistant_user,
    create_assistant_log,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_assistant_log_cross_check.id}/end",  # noqa
        headers=supervisor_user_token_headers,
    )
    assert r.status_code == 200

    assistant_logs = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(assistant_logs) == 1
    assert assistant_logs[0].user_id == create_supervisor_user.uuid
    assert assistant_logs[0].sds_id == create_sds_analisys_completed.uuid
    assert assistant_logs[0].started_at == datetime.datetime.now()
    assert assistant_logs[0].ended_at == datetime.datetime.now()
    assert assistant_logs[0].deleted_at is None

    sds = crud.sds.get_sds(
        db=db,
        uuid=create_sds_analisys_completed.uuid,
        has_product=True,
        has_section1=True,
        has_section2=True,
        has_section3=True,
        has_section8=True,
        has_section8_acgih=True,
        has_section8_jsoh=True,
        has_section8_dnel_dmel=True,
        has_section9=True,
        has_section14=True,
        has_section15=True,
        has_assistant_log=True,
        has_assistant_log_cross_check=True,
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )
    if sds is None:
        raise Exception
    assert sds.status_id == StatusId.SECOND_CHECK_DONE
    assert sds.status_id != create_sds_analisys_completed.status_id
    assert sds.uuid == create_sds_analisys_completed.uuid
    assert sds.name == create_sds_analisys_completed.name
    assert sds.timestamp == create_sds_analisys_completed.timestamp
    assert sds.company_id == create_sds_analisys_completed.company_id
    assert sds.updated_by == create_sds_analisys_completed.updated_by
    assert sds.deleted_at == create_sds_analisys_completed.deleted_at
    assert sds.published_at == create_sds_analisys_completed.published_at
    assert sds.revised_at == create_sds_analisys_completed.revised_at
    assert sds.note == create_sds_analisys_completed.note

    assert (
        sds.sds_products[0].sds_section2_ghs.explosives
        == create_sds_analisys_completed.sds_products[0].sds_section2_ghs.explosives
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_gases
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.flammable_gases
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.aerosols
        == create_sds_analisys_completed.sds_products[0].sds_section2_ghs.aerosols
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_gases
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.oxidizing_gases
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.gases_under_pressure
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.gases_under_pressure
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_liquids
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.flammable_liquids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.flammable_solids
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.flammable_solids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.self_reactive
        == create_sds_analisys_completed.sds_products[0].sds_section2_ghs.self_reactive
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.pyrophoric_liquids
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.pyrophoric_liquids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.pyrophoric_solids
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.pyrophoric_solids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.self_heating
        == create_sds_analisys_completed.sds_products[0].sds_section2_ghs.self_heating
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.substances_and_mixtures
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.substances_and_mixtures
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_liquids
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.oxidizing_liquids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.oxidizing_solids
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.oxidizing_solids
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.organic_peroxides
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.organic_peroxides
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.corrosive_to_metals
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.corrosive_to_metals
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.desensitized_explosives
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.desensitized_explosives
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_oral
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_oral
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_dermal
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_dermal
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_gases
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_gases
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_vapours
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_vapours
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_dusts
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_dusts
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.acute_toxicity_inhalation_mists
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.acute_toxicity_inhalation_mists
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.skin_corrosion_irritation
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.skin_corrosion_irritation
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.serious_eye_damage_irritation
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.serious_eye_damage_irritation
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.respiratory_sensitization
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.respiratory_sensitization
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.skin_sensitization
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.skin_sensitization
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.germ_cell_mutagenicity
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.germ_cell_mutagenicity
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.carcinogenicity
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.carcinogenicity
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.aspiration_hazard
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.aspiration_hazard
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_acute
    )
    assert (
        sds.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term
    )
    assert (
        sds.sds_products[0].sds_section2_ghs.hazardous_to_the_ozone_layer
        == create_sds_analisys_completed.sds_products[
            0
        ].sds_section2_ghs.hazardous_to_the_ozone_layer
    )

    assert len(sds.sds_products) == len(create_sds_analisys_completed.sds_products)
    assert (
        sds.sds_products[0].name == create_sds_analisys_completed.sds_products[0].name
    )
    assert (
        sds.sds_products[0].sds_id
        == create_sds_analisys_completed.sds_products[0].sds_id
    )
    assert (
        sds.sds_products[0].sds_id
        == create_sds_analisys_completed.sds_products[0].sds_id
    )

    assert (
        sds.sds_products[0].sds_section2_label.bomb
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.bomb
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.fire
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire_circle
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.fire_circle
    )
    assert (
        sds.sds_products[0].sds_section2_label.gas
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.gas
    )
    assert (
        sds.sds_products[0].sds_section2_label.toxic
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.toxic
    )
    assert (
        sds.sds_products[0].sds_section2_label.corrosion
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.corrosion
    )
    assert (
        sds.sds_products[0].sds_section2_label.exclamation
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.exclamation
    )
    assert (
        sds.sds_products[0].sds_section2_label.health
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.health
    )
    assert (
        sds.sds_products[0].sds_section2_label.environment
        == create_sds_analisys_completed.sds_products[0].sds_section2_label.environment
    )

    assert len(sds.assistant_log_cross_checks) == 1
    assert (
        sds.assistant_log_cross_checks[0].started_at
        == create_assistant_log_cross_check.started_at
    )
    assert (
        sds.assistant_log_cross_checks[0].user_id
        == create_assistant_log_cross_check.user_id
    )
    assert (
        sds.assistant_log_cross_checks[0].sds_id
        == create_assistant_log_cross_check.sds_id
    )
    assert sds.assistant_log_cross_checks[0].ended_at == datetime.datetime.now()
    assert len(sds.assistant_logs) == 1
    assert sds.assistant_logs[0].started_at == create_assistant_log.started_at
    assert sds.assistant_logs[0].ended_at == create_assistant_log.ended_at
    assert sds.assistant_logs[0].user_id == create_assistant_log.user_id
    assert sds.assistant_logs[0].sds_id == create_assistant_log.sds_id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sdses_with_assistant_log_start_fail_with_assistant_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_assistant_log_cross_check.id}/end",  # noqa
        headers=assistant_user_token_headers,
    )
    assert r.status_code == 403

    # 先にアシスタントデータを登録した方が残っている
    assistant_logs = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(assistant_logs) == 1
    assert assistant_logs[0].user_id == create_supervisor_user.uuid
    assert assistant_logs[0].sds_id == create_sds_analisys_completed.uuid
    assert assistant_logs[0].started_at == datetime.datetime.now()
    assert assistant_logs[0].ended_at is None
    assert assistant_logs[0].deleted_at is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_sdses_with_assistant_log_start_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    normal_user_token_headers,
    create_sds_analisys_completed,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log_cross_check,
    assistant_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_assistant_log_cross_check.id}/end",  # noqa
        headers=normal_user_token_headers,
    )
    assert r.status_code == 403


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_cross_checking_log_to_assistant_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log,
    create_assistant_log_cross_check,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_assistant_log_cross_check.id}/to_assistant_done",  # noqa
        headers=supervisor_user_token_headers,
    )
    assert r.status_code == 200

    assistant_log_cross_checks = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(assistant_log_cross_checks) == 0
    
    sds = crud.sds.get_sds(
        db=db,
        uuid=create_sds_analisys_completed.uuid,
        has_product=True,
        has_section1=True,
        has_section2=True,
        has_section3=True,
        has_section8=True,
        has_section8_acgih=True,
        has_section8_jsoh=True,
        has_section8_dnel_dmel=True,
        has_section9=True,
        has_section14=True,
        has_section15=True,
        has_assistant_log=True,
        has_assistant_log_cross_check=True,
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )
    if sds is None:
        raise Exception
    assert sds.status_id == StatusId.FIRST_CHECK_DONE


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_admin_update_cross_checking_log_to_assistant_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_supervisor_user,
    create_assistant_user,
    create_assistant_log,
    create_assistant_log_cross_check,
    supervisor_user_token_headers,
    db,
    teardown,
) -> None:
    data = {
        "user_id": create_supervisor_user.uuid,
        "sds_id": create_sds_analisys_completed.uuid,
        "assistant_log_cross_check_id": create_assistant_log_cross_check.id,
        "comment": "test",
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/checks/{create_assistant_log_cross_check.id}/to_assistant_checking",  # noqa
        headers=supervisor_user_token_headers,
        json=data,
    )
    assert r.status_code == 200

    assistant_log_cross_checks = crud.assistant_log_cross_check.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(assistant_log_cross_checks) == 0
    
    sds = crud.sds.get_sds(
        db=db,
        uuid=create_sds_analisys_completed.uuid,
        has_product=True,
        has_section1=True,
        has_section2=True,
        has_section3=True,
        has_section8=True,
        has_section8_acgih=True,
        has_section8_jsoh=True,
        has_section8_dnel_dmel=True,
        has_section9=True,
        has_section14=True,
        has_section15=True,
        has_assistant_log=True,
        has_assistant_log_cross_check=True,
        has_assistant_cannot_assort=True,
        has_sds_type=True,
    )
    if sds is None:
        raise Exception
    assert sds.status_id == StatusId.FIRST_CHECK_PROCESSING

    assistant_logs = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_analisys_completed.uuid
    )
    assert len(assistant_logs) == 1
    assert assistant_logs[0].ended_at is None

    assistant_logs_cross_check_comment = crud.assistant_log_cross_check_comment.get_multi_by_sds_id(db=db, sds_id=create_sds_analisys_completed.uuid)

    assert assistant_logs_cross_check_comment[-1].user_id == create_supervisor_user.uuid
    assert assistant_logs_cross_check_comment[-1].sds_id == create_sds_analisys_completed.uuid
    assert assistant_logs_cross_check_comment[-1].comment == "test"
    

