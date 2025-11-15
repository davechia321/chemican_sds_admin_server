import uuid

import pytest
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app import crud, schemas
from app.tests.utils.creator import create_company_v2

DUPLICATE_ERROR_MESSAGE = "同じ会社と識別子の組み合わせは既に登録されています。"


def _create_company(db: Session):
    return create_company_v2(
        db=db,
        company_id=str(uuid.uuid4()),
        subscription_id=str(uuid.uuid4()),
    )


def _create_custom_export_format(
    db: Session,
    company_id: str,
    export_format: str = "format-1",
    sort: str = "1-01",
    custom_format_key: str = "CustomFormatter",
):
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
    payload = {
        "company_id": company.uuid,
        "file_format": "カスタムCSV",
        "export_format": "カスタム（原料マップ用）",
        "sort": "1-01",
        "custom_format_key": "DainihonToryoGenryoCustomCsv",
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
    _create_custom_export_format(
        db=db,
        company_id=company.uuid,
        export_format="format-duplicate",
        sort="1-01",
        custom_format_key="CustomFormatter",
    )

    response = client.post(
        "/api/v1/admin/custom-export-formats/create",
        json={
            "company_id": company.uuid,
            "file_format": "カスタムCSV",
            "export_format": "format-duplicate",
            "sort": "2-02",
            "custom_format_key": "CustomFormatter",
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
    entity = _create_custom_export_format(
        db=db,
        company_id=company.uuid,
        export_format="format-to-reuse",
        sort="1-01",
        custom_format_key="ReusableKey",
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
        "custom_format_key": "ReusableKey",
    }
    recreate_response = client.post(
        "/api/v1/admin/custom-export-formats/create",
        json=recreate_payload,
    )

    assert recreate_response.status_code == status.HTTP_200_OK
    data = recreate_response.json()
    assert data["export_format"] == recreate_payload["export_format"]
    assert data["sort"] == recreate_payload["sort"]
    stored = crud.company_custom_export_format.get_by_company_id_and_custom_format_key(
        db=db,
        company_id=company.uuid,
        custom_format_key="ReusableKey",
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


def test_delete_custom_export_format_requires_permission(
    client: TestClient,
    db: Session,
    request_as_assistant,
) -> None:
    invalid_id = f"{uuid.uuid4()}_nonexistent"
    response = client.delete(
        f"/api/v1/admin/custom-export-formats/{invalid_id}",
    )

    assert response.status_code == status.HTTP_403_FORBIDDEN
