import datetime

import pytest
from sqlalchemy.orm import Session

from app import crud
from app.schemas.assistant_log import AssistantLogCreate, AssistantLogUpdate


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_create_assistant_log(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    teardown,
) -> None:
    assistant_log_in = AssistantLogCreate(
        id=None,
        user_id=create_assistant_user.uuid,
        sds_id=create_sds_analisys_completed.uuid,
        started_at=datetime.datetime(2022, 9, 10, 20, 0),  # noqa
        ended_at=None,
        deleted_at=None,
    )
    crud.assistant_log.create(db=db, obj_in=assistant_log_in)
    db.commit()

    assistant_log_list = crud.assistant_log.get_by_user_id(
        db=db, user_id=create_assistant_user.uuid
    )

    assert len(assistant_log_list) == 1
    for log in assistant_log_list:
        assert log.user_id == create_assistant_user.uuid
        assert log.sds_id == create_sds_analisys_completed.uuid
        assert log.started_at == datetime.datetime(2022, 9, 10, 20, 0)
        assert log.ended_at is None
        assert log.deleted_at is None


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_update_assistant_log(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    teardown,
) -> None:
    assistant_log_in = AssistantLogUpdate(
        id=create_assistant_log.id,
        user_id=create_assistant_user.uuid,
        sds_id=create_sds_analisys_completed.uuid,
        started_at=datetime.datetime(2022, 9, 10, 20, 0),  # noqa
        ended_at=datetime.datetime(2022, 9, 10, 20, 0),  # noqa
        deleted_at=None,
    )
    crud.assistant_log.update(
        db=db, id=create_assistant_log.id, obj_in=assistant_log_in
    )
    db.commit()

    assistant_log_list = crud.assistant_log.get_by_user_id(
        db=db, user_id=create_assistant_user.uuid
    )

    assert len(assistant_log_list) == 1
    for log in assistant_log_list:
        assert log.user_id == create_assistant_user.uuid
        assert log.sds_id == create_sds_analisys_completed.uuid
        assert log.started_at == datetime.datetime(2022, 9, 10, 20, 0)
        assert log.ended_at == datetime.datetime(2022, 9, 10, 20, 0)
        assert log.deleted_at is None

        assert log.sds.uuid == create_sds_analisys_completed.uuid
        assert log.sds.name == create_sds_analisys_completed.name
        assert log.sds.timestamp == create_sds_analisys_completed.timestamp
        assert log.sds.company_id == create_sds_analisys_completed.company_id
        assert log.sds.published_at == create_sds_analisys_completed.published_at
        assert log.sds.status_id == create_sds_analisys_completed.status_id
        assert log.sds.updated_by == create_sds_analisys_completed.updated_by
        assert log.sds.note == create_sds_analisys_completed.note
        assert log.sds.revised_at == create_sds_analisys_completed.revised_at
        assert log.sds.id == create_sds_analisys_completed.id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    teardown,
) -> None:

    assistant_log_list = crud.assistant_log.get_by_user_id(
        db=db, user_id=create_assistant_user.uuid
    )

    assert len(assistant_log_list) == 1
    for log in assistant_log_list:
        assert log.user_id == create_assistant_user.uuid
        assert log.sds_id == create_sds_analisys_completed.uuid
        assert log.started_at == datetime.datetime(2022, 9, 10, 20, 0)
        assert log.ended_at is None
        assert log.deleted_at is None

        assert log.sds.uuid == create_sds_analisys_completed.uuid
        assert log.sds.name == create_sds_analisys_completed.name
        assert log.sds.timestamp == create_sds_analisys_completed.timestamp
        assert log.sds.company_id == create_sds_analisys_completed.company_id
        assert log.sds.published_at == create_sds_analisys_completed.published_at
        assert log.sds.status_id == create_sds_analisys_completed.status_id
        assert log.sds.updated_by == create_sds_analisys_completed.updated_by
        assert log.sds.note == create_sds_analisys_completed.note
        assert log.sds.revised_at == create_sds_analisys_completed.revised_at
        assert log.sds.id == create_sds_analisys_completed.id


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_get_assistant_logs_not_user_id(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    create_assistant_user2,
    create_assistant_log,
    teardown,
) -> None:

    assistant_log_list = crud.assistant_log.get_by_user_id(
        db=db, user_id=create_assistant_user2.uuid
    )

    assert len(assistant_log_list) == 0


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_count_assistant_logs(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    create_assistant_log,
    teardown,
) -> None:

    result = crud.assistant_log.count_by_user_id(
        db=db, user_id=create_assistant_user.uuid
    )

    assert result == 1


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_count_assistant_logs_not_user_id(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_analisys_completed,
    create_admin_company,
    create_assistant_user,
    create_assistant_user2,
    create_assistant_log,
    teardown,
) -> None:

    result = crud.assistant_log.count_by_user_id(
        db=db, user_id=create_assistant_user2.uuid
    )

    assert result == 0
