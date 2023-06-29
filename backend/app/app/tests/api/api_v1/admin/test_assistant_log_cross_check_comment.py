import datetime

import pytest
from fastapi.testclient import TestClient

from app.core.config import settings

@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_assistant_log_cross_check_comment(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_assistant_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check_comment,
    supervisor_user_token_headers,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/check/comments/{create_sds_analisys_assistant_done.uuid}",  # noqa
        headers=supervisor_user_token_headers,
    )
    assistant_log_cross_check_comments = r.json()

    assert r.status_code == 200
    assert len(assistant_log_cross_check_comments) == 1
    assert assistant_log_cross_check_comments[0]["user_id"] == create_supervisor_user.uuid  # noqa
    assert assistant_log_cross_check_comments[0]["sds_id"] == create_sds_analisys_assistant_done.uuid  # noqa
    assert assistant_log_cross_check_comments[0]["comment"] == create_assistant_log_cross_check_comment.comment  # noqa


