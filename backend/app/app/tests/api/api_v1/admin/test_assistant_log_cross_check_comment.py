import datetime
from types import SimpleNamespace

import pytest
from app.core.config import settings
from fastapi.testclient import TestClient


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_assistant_log_cross_check_comment(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_supervisor_user,
    create_assistant_log_cross_check_comment,
    request_as_supervisor,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_supervisor_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in settings.OKTA_GROUP_ID_ASSISTANT],],
            None,
            None,
        ),
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/assistant/log/cross/check/comments/{create_sds_first_check_done.uuid}",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
    )
    assistant_log_cross_check_comments = r.json()

    assert r.status_code == 200
    assert len(assistant_log_cross_check_comments) == 1
    assert assistant_log_cross_check_comments[0]["user_id"] == create_supervisor_user.uuid  # noqa
    assert assistant_log_cross_check_comments[0]["sds_id"] == create_sds_first_check_done.uuid  # noqa
    assert assistant_log_cross_check_comments[0]["comment"] == create_assistant_log_cross_check_comment.comment  # noqa
    assert assistant_log_cross_check_comments[0]["user"]["first_name"] == create_supervisor_user.first_name  # noqa
    assert assistant_log_cross_check_comments[0]["user"]["last_name"] == create_supervisor_user.last_name  # noqa
    assert assistant_log_cross_check_comments[0]["user"]["uuid"] == create_supervisor_user.uuid  # noqa
