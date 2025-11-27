import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from starlette import status

from app import crud, schemas


def test_create_regulation_success(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a regulation with valid data."""
    # Create a test law first
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=100000007,
            name="Test Law for Regulation",
            name_ja="規制用テスト法令",
            name_en="Test Law for Regulation EN",
        ),
    )
    db.commit()

    data = {
        "id": 200000020,
        "name": "Test Regulation",
        "name_ja": "テスト規制",
        "name_en": "Test Regulation EN",
        "law_id": law.id,
    }

    r = client.post(
        "/api/v1/admin/regulations",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == data["id"]
    assert content["name"] == data["name"]
    assert content["law_id"] == law.id

    # Clean up
    crud.m_regulation.remove(db, id=content["id"])
    crud.m_law.remove(db, id=law.id)


def test_create_regulation_invalid_id_too_small(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a regulation with ID too small (validation should fail)."""
    data = {
        "id": 0,  # Below minimum (1)
        "name": "Test Regulation",
        "name_ja": "テスト規制",
        "name_en": "Test Regulation EN",
        "law_id": 100000000,
    }

    r = client.post(
        "/api/v1/admin/regulations",
        json=data,
    )

    assert r.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_create_regulation_invalid_id_too_large(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a regulation with ID too large (validation should fail)."""
    data = {
        "id": 2147483648,  # Above maximum (2147483647)
        "name": "Test Regulation",
        "name_ja": "テスト規制",
        "name_en": "Test Regulation EN",
        "law_id": 100000000,
    }

    r = client.post(
        "/api/v1/admin/regulations",
        json=data,
    )

    assert r.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_create_regulation_invalid_law_id(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a regulation with invalid law_id (validation should fail)."""
    data = {
        "id": 200000011,
        "name": "Test Regulation",
        "name_ja": "テスト規制",
        "name_en": "Test Regulation EN",
        "law_id": -1,  # Invalid law_id (must be >= 0)
    }

    r = client.post(
        "/api/v1/admin/regulations",
        json=data,
    )

    assert r.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_create_regulation_with_unassigned_law(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a regulation with law_id=0 (not assigned to any law)."""
    data = {
        "id": 200000018,
        "name": "Unassigned Regulation",
        "name_ja": "未割当規制",
        "name_en": "Unassigned Regulation EN",
        "law_id": 0,  # 0 means not assigned
    }

    r = client.post(
        "/api/v1/admin/regulations",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == data["id"]
    assert content["law_id"] == 0

    # Clean up
    crud.m_regulation.remove(db, id=content["id"])


def test_create_regulation_with_non_existent_law_id(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a regulation with non-existent law_id."""
    data = {
        "id": 200000019,
        "name": "Test Regulation",
        "name_ja": "テスト規制",
        "name_en": "Test Regulation EN",
        "law_id": 999999999,  # Non-existent law_id
    }

    r = client.post(
        "/api/v1/admin/regulations",
        json=data,
    )

    assert r.status_code == status.HTTP_400_BAD_REQUEST
    assert "law_id" in r.json()["detail"]


def test_update_regulation_with_non_existent_law_id(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test updating a regulation with non-existent law_id."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=100000013,
            name="Test Law",
            name_ja="テスト法令",
            name_en="Test Law EN",
        ),
    )
    db.commit()

    # Create a regulation
    regulation = crud.m_regulation.create(
        db,
        obj_in=schemas.MRegulationCreate(
            id=200000027,
            name="Test Regulation",
            name_ja="テスト規制",
            name_en="Test Regulation EN",
            law_id=law.id,
        ),
    )
    db.commit()

    # Try to update with non-existent law_id
    update_data = {
        "law_id": 999999999,  # Non-existent law_id
    }

    r = client.put(
        f"/api/v1/admin/regulations/{regulation.id}",
        json=update_data,
    )

    assert r.status_code == status.HTTP_400_BAD_REQUEST
    assert "law_id" in r.json()["detail"]

    # Clean up
    crud.m_regulation.remove(db, id=regulation.id)
    crud.m_law.remove(db, id=law.id)


def test_read_regulations_list(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading regulations list."""
    r = client.get("/api/v1/admin/regulations")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert "total" in content
    assert "items" in content
    assert isinstance(content["items"], list)


def test_read_regulations_filter_by_law_id(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test filtering regulations by law_id."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=100000008,
            name="Filter Test Law",
            name_ja="フィルターテスト法令",
            name_en="Filter Test Law EN",
        ),
    )
    db.commit()

    # Create regulations for this law
    regulation1 = crud.m_regulation.create(
        db,
        obj_in=schemas.MRegulationCreate(
            id=200000021,
            name="Regulation 1",
            name_ja="規制1",
            name_en="Regulation 1 EN",
            law_id=law.id,
        ),
    )
    regulation2 = crud.m_regulation.create(
        db,
        obj_in=schemas.MRegulationCreate(
            id=200000022,
            name="Regulation 2",
            name_ja="規制2",
            name_en="Regulation 2 EN",
            law_id=law.id,
        ),
    )
    db.commit()

    # Filter by law_id
    r = client.get(f"/api/v1/admin/regulations?law_id={law.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["total"] >= 2
    regulation_ids = [item["id"] for item in content["items"]]
    assert regulation1.id in regulation_ids
    assert regulation2.id in regulation_ids

    # Clean up
    crud.m_regulation.remove(db, id=regulation1.id)
    crud.m_regulation.remove(db, id=regulation2.id)
    crud.m_law.remove(db, id=law.id)


def test_read_regulations_with_search(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test searching regulations by ID and name."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=100000009,
            name="Search Test Law",
            name_ja="検索テスト法令",
            name_en="Search Test Law EN",
        ),
    )
    db.commit()

    # Create a regulation
    regulation = crud.m_regulation.create(
        db,
        obj_in=schemas.MRegulationCreate(
            id=200000023,
            name="Searchable Regulation",
            name_ja="検索可能規制",
            name_en="Searchable Regulation EN",
            law_id=law.id,
        ),
    )
    db.commit()

    # Search by ID
    r = client.get(f"/api/v1/admin/regulations?q={regulation.id}")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["total"] >= 1
    assert any(item["id"] == regulation.id for item in content["items"])

    # Search by name
    r = client.get("/api/v1/admin/regulations?q=Searchable")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["total"] >= 1
    assert any(item["id"] == regulation.id for item in content["items"])

    # Clean up
    crud.m_regulation.remove(db, id=regulation.id)
    crud.m_law.remove(db, id=law.id)


def test_read_regulation_by_id(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading a specific regulation by ID."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=100000010,
            name="Test Law",
            name_ja="テスト法令",
            name_en="Test Law EN",
        ),
    )
    db.commit()

    # Create a regulation
    regulation = crud.m_regulation.create(
        db,
        obj_in=schemas.MRegulationCreate(
            id=200000024,
            name="Test Regulation",
            name_ja="テスト規制",
            name_en="Test Regulation EN",
            law_id=law.id,
        ),
    )
    db.commit()

    r = client.get(f"/api/v1/admin/regulations/{regulation.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == regulation.id
    assert content["name"] == regulation.name

    # Clean up
    crud.m_regulation.remove(db, id=regulation.id)
    crud.m_law.remove(db, id=law.id)


def test_read_regulation_not_found(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading a non-existent regulation."""
    r = client.get("/api/v1/admin/regulations/299999999")

    assert r.status_code == status.HTTP_404_NOT_FOUND


def test_update_regulation(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test updating a regulation."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=100000011,
            name="Test Law",
            name_ja="テスト法令",
            name_en="Test Law EN",
        ),
    )
    db.commit()

    # Create a regulation
    regulation = crud.m_regulation.create(
        db,
        obj_in=schemas.MRegulationCreate(
            id=200000025,
            name="Original Regulation",
            name_ja="元の規制",
            name_en="Original Regulation EN",
            law_id=law.id,
        ),
    )
    db.commit()

    # Update the regulation
    update_data = {
        "name": "Updated Regulation",
        "name_ja": "更新された規制",
    }

    r = client.put(
        f"/api/v1/admin/regulations/{regulation.id}",
        json=update_data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["name"] == update_data["name"]
    assert content["name_ja"] == update_data["name_ja"]
    assert content["name_en"] == regulation.name_en  # Unchanged
    assert content["law_id"] == law.id  # Unchanged

    # Clean up
    crud.m_regulation.remove(db, id=regulation.id)
    crud.m_law.remove(db, id=law.id)


def test_delete_regulation_success(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test deleting a regulation with no SDS references."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=100000012,
            name="Test Law",
            name_ja="テスト法令",
            name_en="Test Law EN",
        ),
    )
    db.commit()

    # Create a regulation
    regulation = crud.m_regulation.create(
        db,
        obj_in=schemas.MRegulationCreate(
            id=200000026,
            name="To Be Deleted",
            name_ja="削除される規制",
            name_en="To Be Deleted EN",
            law_id=law.id,
        ),
    )
    db.commit()

    r = client.delete(f"/api/v1/admin/regulations/{regulation.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == regulation.id

    # Verify deletion
    r = client.get(f"/api/v1/admin/regulations/{regulation.id}")
    assert r.status_code == status.HTTP_404_NOT_FOUND

    # Clean up
    crud.m_law.remove(db, id=law.id)
