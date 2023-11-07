import datetime

import pytest
from app import crud
from app.constant.enum import StatusId
from app.core.config import settings
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_reanalysis_sds_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_admin_company,
    create_admin_user,
    create_assistant_log_cross_check_admin,
    create_assistant_user,
    create_assistant_log,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/sdses/{create_sds_second_check_done.uuid}/reanalysis",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )

    assert r.status_code == 200

    sds = crud.sds.get_sds(db=db, uuid=create_sds_second_check_done.uuid, has_assistant_log=True, has_assistant_log_cross_check=True)
    assert sds.status_id == StatusId.ASSORT # type: ignore
    assert len(sds.assistant_logs) == 0 # type: ignore
    assert len(sds.assistant_log_cross_checks) == 0 # type: ignore


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_reanalysis_sds_fail_with_status_id_is_not_second_check_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing_nodata,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/sdses/{create_sds_first_check_processing_nodata.uuid}/reanalysis",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )

    assert r.status_code == 400

    sds = crud.sds.get_sds(db=db, uuid=create_sds_first_check_processing_nodata.uuid, has_assistant_log=True, has_assistant_log_cross_check=True)
    assert sds.status_id == StatusId.FIRST_CHECK_PROCESSING # type: ignore


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_reanalysis_sds_fail_with_other_company_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check,
    create_assistant_user,
    create_assistant_log,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/sdses/{create_sds_second_check_done.uuid}/reanalysis",  # noqa
        headers=other_company_user_token_headers,
        json=data,
    )

    assert r.status_code == 400

    sds = crud.sds.get_sds(db=db, uuid=create_sds_second_check_done.uuid, has_assistant_log=True, has_assistant_log_cross_check=True)
    assert sds.status_id == StatusId.SECOND_CHECK_DONE # type: ignore
    assert len(sds.assistant_logs) == 1 # type: ignore
    assert len(sds.assistant_log_cross_checks) == 1 # type: ignore