import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from starlette import status

from app import crud, schemas


def test_create_law_success(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a law with valid data."""
    data = {
        "id": 100000001,
        "name": "Test Law",
        "name_ja": "テスト法令",
        "name_en": "Test Law EN",
    }

    r = client.post(
        "/api/v1/admin/laws",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == data["id"]
    assert content["name"] == data["name"]
    assert content["name_ja"] == data["name_ja"]
    assert content["name_en"] == data["name_en"]

    # Clean up
    crud.m_law.remove(db, id=content["id"])


def test_create_law_invalid_id_too_small(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a law with ID too small (validation should fail)."""
    data = {
        "id": 0,  # Below minimum (1)
        "name": "Test Law",
        "name_ja": "テスト法令",
        "name_en": "Test Law EN",
    }

    r = client.post(
        "/api/v1/admin/laws",
        json=data,
    )

    assert r.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_create_law_invalid_id_too_large(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a law with ID too large (validation should fail)."""
    data = {
        "id": 2147483648,  # Above maximum (2147483647)
        "name": "Test Law",
        "name_ja": "テスト法令",
        "name_en": "Test Law EN",
    }

    r = client.post(
        "/api/v1/admin/laws",
        json=data,
    )

    assert r.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_read_laws_list(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading laws list."""
    r = client.get("/api/v1/admin/laws")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert "total" in content
    assert "items" in content
    assert isinstance(content["items"], list)


def test_read_laws_with_search(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test searching laws by ID and name."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=100000002,
            name="Searchable Law",
            name_ja="検索可能法令",
            name_en="Searchable Law EN",
        ),
    )
    db.commit()

    # Search by ID
    r = client.get(f"/api/v1/admin/laws?q={law.id}")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["total"] >= 1
    assert any(item["id"] == law.id for item in content["items"])

    # Search by name
    r = client.get("/api/v1/admin/laws?q=Searchable")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["total"] >= 1
    assert any(item["id"] == law.id for item in content["items"])

    # Clean up
    crud.m_law.remove(db, id=law.id)


def test_read_law_by_id(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading a specific law by ID."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=100000003,
            name="Test Law",
            name_ja="テスト法令",
            name_en="Test Law EN",
        ),
    )
    db.commit()

    r = client.get(f"/api/v1/admin/laws/{law.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == law.id
    assert content["name"] == law.name

    # Clean up
    crud.m_law.remove(db, id=law.id)


def test_read_law_not_found(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading a non-existent law."""
    r = client.get("/api/v1/admin/laws/999999999")

    assert r.status_code == status.HTTP_404_NOT_FOUND


def test_update_law(
    client: TestClient,
    db: Session,
    create_superuser,
    request_as_admin,
) -> None:
    """Test updating a law."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=100000004,
            name="Original Law",
            name_ja="元の法令",
            name_en="Original Law EN",
        ),
    )
    db.commit()

    # Update the law
    update_data = {
        "name": "Updated Law",
        "name_ja": "更新された法令",
    }

    r = client.put(
        f"/api/v1/admin/laws/{law.id}",
        json=update_data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["name"] == update_data["name"]
    assert content["name_ja"] == update_data["name_ja"]
    assert content["name_en"] == law.name_en  # Unchanged

    # Clean up
    crud.m_law.remove(db, id=law.id)


def test_delete_law_success(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test deleting a law with no references."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=100000005,
            name="To Be Deleted",
            name_ja="削除される法令",
            name_en="To Be Deleted EN",
        ),
    )
    db.commit()

    r = client.delete(f"/api/v1/admin/laws/{law.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == law.id

    # Verify deletion
    r = client.get(f"/api/v1/admin/laws/{law.id}")
    assert r.status_code == status.HTTP_404_NOT_FOUND


def test_delete_law_with_regulations(
    client: TestClient,
    db: Session,
    create_superuser,
    request_as_admin,
) -> None:
    """Test deleting a law that has associated regulations (should fail)."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=100000006,
            name="Law with Regulations",
            name_ja="規制がある法令",
            name_en="Law with Regulations EN",
        ),
    )
    db.commit()

    # Create a regulation referencing this law
    regulation = crud.m_regulation.create(
        db,
        obj_in=schemas.MRegulationCreate(
            id=200000019,
            name="Test Regulation",
            name_ja="テスト規制",
            name_en="Test Regulation EN",
            law_id=law.id,
        ),
    )
    db.commit()

    # Try to delete the law
    r = client.delete(f"/api/v1/admin/laws/{law.id}")

    assert r.status_code == status.HTTP_400_BAD_REQUEST
    assert "参照されている" in r.json()["detail"]

    # Clean up
    crud.m_regulation.remove(db, id=regulation.id)
    crud.m_law.remove(db, id=law.id)
