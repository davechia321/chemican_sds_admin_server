from datetime import datetime, timezone
from types import SimpleNamespace
import uuid

import pytest
from app import crud, schemas
from app.constant.enum import LanguageId, StatusId, RoleId, PlanId
from app.core.config import settings
from app.tests.utils.utils import random_email

from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.MANAGER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="success"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="success"),
      pytest.param(RoleId.USER_ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_update_sds_type(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
) -> None:
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=settings.FIRST_SUPERUSER_COMPANY_UUID,
        next_paid_at=None,
        plan_id=PlanId.FREE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841
    admin_email = random_email()
    admin_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=admin_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=admin_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=settings.FIRST_SUPERUSER_COMPANY_UUID,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    db.commit()

    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=admin_email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId(role_id).to_okta_group_id()]],
            None,
            None,
        ),
    )
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == expected_status

    if expected_status != status.HTTP_200_OK:
        return

    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_assort.uuid
    assert sds_type.language_id == data["language_id"]
    assert sds_type.fee == data["fee"]
    assert sds_type.is_embedded == data["is_embedded"]


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_fail_with_wrong_uuid(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_superuser,
    request_as_admin,
    db,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=settings.FIRST_SUPERUSER,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId.ADMIN.to_okta_group_id()]],
            None,
            None,
        ),
    )
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/wronguuid",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == 400


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_fail_with_assistant_checking(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_superuser,
    request_as_admin,
    db,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=settings.FIRST_SUPERUSER,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId.ADMIN.to_okta_group_id()]],
            None,
            None,
        ),
    )
    data = {
        "id": 1,
        "sds_id": create_sds_first_check_processing.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_first_check_processing.uuid}",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == 400


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_success_and_assistant_log_start_with_admin(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_superuser,
    request_as_admin,
    db,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=settings.FIRST_SUPERUSER,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId.ADMIN.to_okta_group_id()]],
            None,
            None,
        ),
    )
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == 200

    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_assort.uuid
    assert sds_type.language_id == data["language_id"]
    assert sds_type.fee == data["fee"]
    assert sds_type.is_embedded == data["is_embedded"]

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(sds_types) == 1
    assert sds_types[0].user_id == create_superuser["user"].uuid

    sds = crud.sds.get_sds(db=db, uuid=create_sds_assort.uuid)
    assert sds.status_id == StatusId.FIRST_CHECK_PROCESSING


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_success_with_manager(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_manager_user,
    request_as_manager,
    db,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_manager_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId.MANAGER.to_okta_group_id()]],
            None,
            None,
        ),
    )
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == 200
    sds_type = crud.sds_type.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )

    assert sds_type is not None
    assert sds_type.sds_id == create_sds_assort.uuid
    assert sds_type.language_id == data["language_id"]
    assert sds_type.fee == data["fee"]
    assert sds_type.is_embedded == data["is_embedded"]

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(sds_types) == 1
    assert sds_types[0].user_id == create_manager_user.uuid

    sds = crud.sds.get_sds(db=db, uuid=create_sds_assort.uuid)
    assert sds.status_id == StatusId.FIRST_CHECK_PROCESSING


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_supervisor(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_supervisor_user,
    request_as_supervisor,
    db,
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
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId.SUPERVISOR.to_okta_group_id()]],
            None,
            None,
        ),
    )
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == 403

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(sds_types) == 0


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_assistant(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    create_assistant_user,
    request_as_customer_company_user,
    db,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_assistant_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId.ASSISTANT.to_okta_group_id()]],
            None,
            None,
        ),
    )
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == 403

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(sds_types) == 0


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_admin_company,
    request_as_customer_company_user,
    db,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=create_user.email,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [],
            None,
            None,
        ),
    )
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_assort.uuid}/assistant/log/start",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == 403

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(sds_types) == 0


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_wrong_uuid(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_superuser,
    request_as_admin,
    db,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=settings.FIRST_SUPERUSER,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId.ADMIN.to_okta_group_id()]],
            None,
            None,
        ),
    )
    data = {
        "id": 1,
        "sds_id": create_sds_assort.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/wronguuid/assistant/log/start",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == 400

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_assort.uuid
    )
    assert len(sds_types) == 0


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_admin_update_sds_type_and_assistant_log_start_fail_with_assistant_checking(  # noqa
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing,
    create_superuser,
    request_as_admin,
    db,
    teardown,
    mocker,
) -> None:
    mocker.patch(
        "app.api.deps.verify_okta_token",
        return_value=(
            None,
            dict(
                sub=settings.FIRST_SUPERUSER,
            ),
            None,
            None,
        ),
    )
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [*[SimpleNamespace(**dict(id=id)) for id in RoleId.ADMIN.to_okta_group_id()]],
            None,
            None,
        ),
    )
    data = {
        "id": 1,
        "sds_id": create_sds_first_check_processing.uuid,
        "language_id": LanguageId.EN,
        "is_embedded": True,
        "fee": 10000,
    }
    r = client.put(
        f"{settings.API_SERVER_PATH_PREFIX}/admin/sds_types/{create_sds_first_check_processing.uuid}/assistant/log/start",  # noqa
        headers=dict(Authorization="Bearer thisismocktoken"),
        json=data,
    )
    assert r.status_code == 400

    sds_types = crud.assistant_log.get_by_sds_id(
        db=db, sds_id=create_sds_first_check_processing.uuid
    )
    assert len(sds_types) == 0
