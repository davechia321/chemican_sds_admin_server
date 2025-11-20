import uuid
from typing import Optional
from types import SimpleNamespace

import pytest
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy import text
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api.api_v1.endpoints.admin.custom_export import (
    _parse_custom_export_format_id,
)
from app.tests.utils.creator import create_company_v2

DUPLICATE_ERROR_MESSAGE = "同じ会社と識別子の組み合わせは既に登録されています。"


@pytest.fixture(autouse=True)
def cleanup_company_custom_export_formats(db: Session):
    yield
    db.execute(text("TRUNCATE company_custom_export_format RESTART IDENTITY"))
    db.commit()


def _create_company(db: Session):
    return create_company_v2(
        db=db,
        company_id=str(uuid.uuid4()),
        subscription_id=str(uuid.uuid4()),
    )


def _create_custom_export_format(
    db: Session,
    company_id: str,
    export_format: Optional[str] = None,
    sort: str = "1-01",
    custom_format_key: Optional[str] = None,
):
    if export_format is None:
        export_format = f"format-{uuid.uuid4()}"
    if custom_format_key is None:
        custom_format_key = f"CustomFormatter-{uuid.uuid4().hex}"
    entity = crud.company_custom_export_format.create_with_validation(
        db=db,
        obj_in=schemas.CustomExportFormatCreate(
            company_id=company_id,
            file_format="カスタムCSV",
            export_format=export_format,
            sort=sort,
            custom_format_key=custom_format_key,
        ),
    )
    db.commit()
    db.refresh(entity)
    return entity


def test_create_custom_export_format_success(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    company = _create_company(db)
    export_format = f"カスタム-{uuid.uuid4()}"
    custom_format_key = f"DainihonToryoGenryoCustomCsv-{uuid.uuid4().hex}"
    payload = {
        "company_id": company.uuid,
        "file_format": "カスタムCSV",
        "export_format": export_format,
        "sort": "1-01",
        "custom_format_key": custom_format_key,
    }

    response = client.post(
        "/api/v1/admin/custom-export-formats/create",
        json=payload,
    )

    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["company_id"] == payload["company_id"]
    assert data["company_name"] == company.name
    assert data["file_format"] == payload["file_format"]
    assert data["export_format"] == payload["export_format"]
    assert data["sort"] == payload["sort"]
    assert data["custom_format_key"] == payload["custom_format_key"]
    assert data["id"] == f"{company.uuid}_{payload['custom_format_key']}"
    assert "created_at" in data
    assert "updated_at" in data

    stored = crud.company_custom_export_format.get_by_company_id_and_custom_format_key(
        db=db,
        company_id=company.uuid,
        custom_format_key=payload["custom_format_key"],
    )
    assert stored is not None


def test_create_custom_export_format_duplicate_returns_conflict(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    company = _create_company(db)
    duplicate_export_format = f"format-duplicate-{uuid.uuid4()}"
    duplicate_custom_key = f"CustomFormatter-{uuid.uuid4().hex}"
    _create_custom_export_format(
        db=db,
        company_id=company.uuid,
        export_format=duplicate_export_format,
        sort="1-01",
        custom_format_key=duplicate_custom_key,
    )

    response = client.post(
        "/api/v1/admin/custom-export-formats/create",
        json={
            "company_id": company.uuid,
            "file_format": "カスタムCSV",
            "export_format": duplicate_export_format,
            "sort": "2-02",
            "custom_format_key": duplicate_custom_key,
        },
    )

    assert response.status_code == status.HTTP_409_CONFLICT
    assert response.json()["detail"] == DUPLICATE_ERROR_MESSAGE


def test_create_custom_export_format_after_soft_delete(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    company = _create_company(db)
    reusable_key = f"ReusableKey-{uuid.uuid4().hex}"
    initial_format = f"format-to-reuse-{uuid.uuid4()}"
    entity = _create_custom_export_format(
        db=db,
        company_id=company.uuid,
        export_format=initial_format,
        sort="1-01",
        custom_format_key=reusable_key,
    )

    composite_id = f"{entity.company_id}_{entity.custom_format_key}"
    delete_response = client.delete(
        f"/api/v1/admin/custom-export-formats/{composite_id}",
    )
    assert delete_response.status_code == status.HTTP_204_NO_CONTENT

    recreate_payload = {
        "company_id": company.uuid,
        "file_format": "カスタムCSV",
        "export_format": "format-restored",
        "sort": "2-02",
        "custom_format_key": reusable_key,
    }
    recreate_response = client.post(
        "/api/v1/admin/custom-export-formats/create",
        json=recreate_payload,
    )

    assert recreate_response.status_code == status.HTTP_200_OK
    data = recreate_response.json()
    assert data["export_format"] == recreate_payload["export_format"]
    assert data["sort"] == recreate_payload["sort"]
    db.expire_all()
    stored = crud.company_custom_export_format.get_by_company_id_and_custom_format_key(
        db=db,
        company_id=company.uuid,
        custom_format_key=reusable_key,
        include_deleted=True,
    )
    assert stored is not None
    assert stored.deleted_at is None
    assert stored.export_format == recreate_payload["export_format"]


def test_create_custom_export_format_company_not_found(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    response = client.post(
        "/api/v1/admin/custom-export-formats/create",
        json={
            "company_id": str(uuid.uuid4()),
            "file_format": "カスタムCSV",
            "export_format": "missing-company",
            "sort": "1-01",
            "custom_format_key": "MissingCompanyKey",
        },
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json()["detail"] == "company_not_found"


def test_create_custom_export_format_invalid_file_format(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    company = _create_company(db)
    response = client.post(
        "/api/v1/admin/custom-export-formats/create",
        json={
            "company_id": company.uuid,
            "file_format": "INVALID",
            "export_format": "format",
            "sort": "1-01",
            "custom_format_key": "InvalidFormatKey",
        },
    )

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_delete_custom_export_format_success(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    company = _create_company(db)
    entity = _create_custom_export_format(db=db, company_id=company.uuid)

    composite_id = f"{entity.company_id}_{entity.custom_format_key}"
    response = client.delete(
        f"/api/v1/admin/custom-export-formats/{composite_id}",
    )

    assert response.status_code == status.HTTP_204_NO_CONTENT

    db.expire_all()
    deleted = crud.company_custom_export_format.get_by_company_id_and_custom_format_key(
        db=db,
        company_id=entity.company_id,
        custom_format_key=entity.custom_format_key,
        include_deleted=True,
    )
    assert deleted is not None
    assert deleted.deleted_at is not None


def test_delete_custom_export_format_not_found(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    invalid_id = f"{uuid.uuid4()}_nonexistent"
    response = client.delete(
        f"/api/v1/admin/custom-export-formats/{invalid_id}",
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json()["detail"] == "custom_export_format_not_found"


def test_delete_custom_export_format_invalid_identifier_returns_bad_request(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    response = client.delete(
        "/api/v1/admin/custom-export-formats/invalid",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert response.json()["detail"] == "invalid_custom_export_format_id"


def test_delete_custom_export_format_requires_permission(
    client: TestClient,
    db: Session,
    request_as_assistant,
    mocker,
) -> None:
    mocker.patch(
        "okta.client.Client.list_user_groups",
        return_value=(
            [SimpleNamespace(id="00g1nu6trlu0qpN8k1d8")],
            None,
            None,
        ),
    )
    invalid_id = f"{uuid.uuid4()}_nonexistent"
    response = client.delete(
        f"/api/v1/admin/custom-export-formats/{invalid_id}",
    )

    assert response.status_code == status.HTTP_403_FORBIDDEN


def test_parse_custom_export_format_id_success() -> None:
    result = _parse_custom_export_format_id("company_customFmtKey")

    assert result == ("company", "customFmtKey")


@pytest.mark.parametrize(
    "raw_id",
    [
        "companyidonly",
        "_missing_company",
        "missing_key_",
    ],
)
def test_parse_custom_export_format_id_returns_none_when_invalid(raw_id: str) -> None:
    assert _parse_custom_export_format_id(raw_id) is None
