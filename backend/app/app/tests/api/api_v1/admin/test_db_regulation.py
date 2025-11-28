import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from starlette import status

from app import crud, schemas


def test_create_db_regulation_success(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a db_regulation with valid data."""
    # Create a test law first
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=999000101,
            name="Test Law for DbRegulation",
            name_ja="DbRegulation用テスト法令",
            name_en="Test Law for DbRegulation EN",
        ),
    )
    db.commit()

    data = {
        "id": 999100001,
        "name_ja": "テストDB規制",
        "name_en": "Test DB Regulation EN",
        "law_id": law.id,
    }

    r = client.post(
        "/api/v1/admin/db-regulations",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == data["id"]
    assert content["name_ja"] == data["name_ja"]
    assert content["law_id"] == law.id

    # Clean up
    crud.db_regulation.remove(db, id=content["id"])
    db.commit()
    crud.m_law.remove(db, id=law.id)
    db.commit()


def test_create_db_regulation_duplicate_id(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a db_regulation with duplicate ID."""
    # Create a test law first
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=999000102,
            name="Test Law",
            name_ja="テスト法令",
            name_en="Test Law EN",
        ),
    )
    db.commit()

    # Create first db_regulation
    first_data = {
        "id": 999100002,
        "name_ja": "最初のDB規制",
        "name_en": "First DB Regulation",
        "law_id": law.id,
    }
    r = client.post("/api/v1/admin/db-regulations", json=first_data)
    assert r.status_code == status.HTTP_200_OK

    # Try to create with same ID
    duplicate_data = {
        "id": 999100002,
        "name_ja": "重複DB規制",
        "name_en": "Duplicate DB Regulation",
        "law_id": law.id,
    }
    r = client.post("/api/v1/admin/db-regulations", json=duplicate_data)
    assert r.status_code == status.HTTP_400_BAD_REQUEST

    # Clean up
    crud.db_regulation.remove(db, id=first_data["id"])
    db.commit()
    crud.m_law.remove(db, id=law.id)
    db.commit()


@pytest.mark.parametrize(
    ["id_value", "law_id", "expected_status", "error_field"],
    [
        pytest.param(
            0, 999000000,
            status.HTTP_422_UNPROCESSABLE_ENTITY, None,
            id="id_too_small"
        ),
        pytest.param(
            2147483648, 999000000,
            status.HTTP_400_BAD_REQUEST, None,
            id="id_too_large"
        ),
        pytest.param(
            999100010, 999999999,
            status.HTTP_400_BAD_REQUEST, "law_id",
            id="non_existent_law_id"
        ),
    ],
)
def test_create_db_regulation_validation(
    client: TestClient,
    db: Session,
    request_as_admin,
    id_value: int,
    law_id: int,
    expected_status: int,
    error_field: str,
) -> None:
    """Test db_regulation creation validation."""
    data = {
        "id": id_value,
        "name_ja": "テストDB規制",
        "name_en": "Test DB Regulation EN",
        "law_id": law_id,
    }

    r = client.post("/api/v1/admin/db-regulations", json=data)

    assert r.status_code == expected_status
    if error_field:
        assert error_field in r.json()["detail"]


def test_update_db_regulation_invalid_law_id(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test updating a db_regulation with non-existent law_id."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=999000109,
            name="Test Law",
            name_ja="テスト法令",
            name_en="Test Law EN",
        ),
    )
    db.commit()

    # Create a db_regulation
    db_reg = crud.db_regulation.create(
        db,
        obj_in=schemas.DbRegulationCreate(
            id=999100011,
            name_ja="テストDB規制",
            name_en="Test DB Regulation",
            law_id=law.id,
        ),
    )
    db.commit()

    # Try to update with non-existent law_id
    update_data = {
        "law_id": 999999999,  # Non-existent law_id
    }

    r = client.put(
        f"/api/v1/admin/db-regulations/{db_reg.id}",
        json=update_data,
    )

    assert r.status_code == status.HTTP_400_BAD_REQUEST
    assert "law_id" in r.json()["detail"]

    # Clean up
    crud.db_regulation.remove(db, id=db_reg.id)
    db.commit()
    crud.m_law.remove(db, id=law.id)
    db.commit()


def test_read_db_regulations_list(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading db_regulations list."""
    r = client.get("/api/v1/admin/db-regulations")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert "total" in content
    assert "items" in content
    assert isinstance(content["items"], list)


def test_read_db_regulations_filter_by_law_id(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test filtering db_regulations by law_id."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=999000103,
            name="Filter Test Law",
            name_ja="フィルターテスト法令",
            name_en="Filter Test Law EN",
        ),
    )
    db.commit()

    # Create db_regulations for this law
    db_reg1 = crud.db_regulation.create(
        db,
        obj_in=schemas.DbRegulationCreate(
            id=999100003,
            name_ja="DB規制1",
            name_en="DB Regulation 1",
            law_id=law.id,
        ),
    )
    db_reg2 = crud.db_regulation.create(
        db,
        obj_in=schemas.DbRegulationCreate(
            id=999100004,
            name_ja="DB規制2",
            name_en="DB Regulation 2",
            law_id=law.id,
        ),
    )
    db.commit()

    # Filter by law_id
    r = client.get(f"/api/v1/admin/db-regulations?law_id={law.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["total"] >= 2
    regulation_ids = [item["id"] for item in content["items"]]
    assert db_reg1.id in regulation_ids
    assert db_reg2.id in regulation_ids

    # Clean up
    crud.db_regulation.remove(db, id=db_reg1.id)
    db.commit()
    crud.db_regulation.remove(db, id=db_reg2.id)
    db.commit()
    crud.m_law.remove(db, id=law.id)
    db.commit()


def test_read_db_regulations_with_search(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test searching db_regulations by ID and name."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=999000104,
            name="Search Test Law",
            name_ja="検索テスト法令",
            name_en="Search Test Law EN",
        ),
    )
    db.commit()

    # Create a db_regulation
    db_reg = crud.db_regulation.create(
        db,
        obj_in=schemas.DbRegulationCreate(
            id=999100005,
            name_ja="検索可能DB規制",
            name_en="Searchable DB Regulation",
            law_id=law.id,
        ),
    )
    db.commit()

    # Search by ID
    r = client.get(f"/api/v1/admin/db-regulations?q={db_reg.id}")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["total"] >= 1
    assert any(item["id"] == db_reg.id for item in content["items"])

    # Search by name_ja
    r = client.get("/api/v1/admin/db-regulations?q=検索可能")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["total"] >= 1
    assert any(item["id"] == db_reg.id for item in content["items"])

    # Clean up
    crud.db_regulation.remove(db, id=db_reg.id)
    db.commit()
    crud.m_law.remove(db, id=law.id)
    db.commit()


def test_read_db_regulation_by_id(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading a specific db_regulation by ID."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=999000105,
            name="Test Law",
            name_ja="テスト法令",
            name_en="Test Law EN",
        ),
    )
    db.commit()

    # Create a db_regulation
    db_reg = crud.db_regulation.create(
        db,
        obj_in=schemas.DbRegulationCreate(
            id=999100006,
            name_ja="テストDB規制",
            name_en="Test DB Regulation",
            law_id=law.id,
        ),
    )
    db.commit()

    r = client.get(f"/api/v1/admin/db-regulations/{db_reg.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == db_reg.id
    assert content["name_ja"] == db_reg.name_ja

    # Clean up
    crud.db_regulation.remove(db, id=db_reg.id)
    db.commit()
    crud.m_law.remove(db, id=law.id)
    db.commit()


def test_read_db_regulation_not_found(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading a non-existent db_regulation."""
    r = client.get("/api/v1/admin/db-regulations/999999999")

    assert r.status_code == status.HTTP_404_NOT_FOUND


def test_update_db_regulation(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test updating a db_regulation."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=999000106,
            name="Test Law",
            name_ja="テスト法令",
            name_en="Test Law EN",
        ),
    )
    db.commit()

    # Create a db_regulation
    db_reg = crud.db_regulation.create(
        db,
        obj_in=schemas.DbRegulationCreate(
            id=999100007,
            name_ja="元のDB規制",
            name_en="Original DB Regulation",
            law_id=law.id,
        ),
    )
    db.commit()

    # Update the db_regulation
    update_data = {
        "name_ja": "更新されたDB規制",
        "name_en": "Updated DB Regulation",
    }

    r = client.put(
        f"/api/v1/admin/db-regulations/{db_reg.id}",
        json=update_data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["name_ja"] == update_data["name_ja"]
    assert content["name_en"] == update_data["name_en"]
    assert content["law_id"] == law.id

    # Clean up
    crud.db_regulation.remove(db, id=db_reg.id)
    db.commit()
    crud.m_law.remove(db, id=law.id)
    db.commit()


def test_delete_db_regulation_success(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test deleting a db_regulation."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=999000107,
            name="Test Law",
            name_ja="テスト法令",
            name_en="Test Law EN",
        ),
    )
    db.commit()

    # Create a db_regulation
    db_reg = crud.db_regulation.create(
        db,
        obj_in=schemas.DbRegulationCreate(
            id=999100008,
            name_ja="削除されるDB規制",
            name_en="To Be Deleted",
            law_id=law.id,
        ),
    )
    db.commit()

    r = client.delete(f"/api/v1/admin/db-regulations/{db_reg.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == db_reg.id

    # Verify deletion
    r = client.get(f"/api/v1/admin/db-regulations/{db_reg.id}")
    assert r.status_code == status.HTTP_404_NOT_FOUND

    # Clean up
    crud.m_law.remove(db, id=law.id)
    db.commit()


def test_db_regulation_with_m_regulation_mapping(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test db_regulation with m_regulation mapping."""
    # Create a test law
    law = crud.m_law.create(
        db,
        obj_in=schemas.MLawCreate(
            id=999000108,
            name="Test Law",
            name_ja="テスト法令",
            name_en="Test Law EN",
        ),
    )
    db.commit()

    # Create m_regulations
    m_reg1 = crud.m_regulation.create(
        db,
        obj_in=schemas.MRegulationCreate(
            id=999200101,
            name="M Regulation 1",
            name_ja="M規制1",
            name_en="M Regulation 1 EN",
            law_id=law.id,
        ),
    )
    m_reg2 = crud.m_regulation.create(
        db,
        obj_in=schemas.MRegulationCreate(
            id=999200102,
            name="M Regulation 2",
            name_ja="M規制2",
            name_en="M Regulation 2 EN",
            law_id=law.id,
        ),
    )
    db.commit()

    # Create a db_regulation
    db_reg = crud.db_regulation.create(
        db,
        obj_in=schemas.DbRegulationCreate(
            id=999100009,
            name_ja="マッピングテストDB規制",
            name_en="Mapping Test DB Regulation",
            law_id=law.id,
        ),
    )
    db.commit()

    # Update with m_regulation_ids mapping
    update_data = {
        "m_regulation_ids": [m_reg1.id, m_reg2.id],
    }

    r = client.put(
        f"/api/v1/admin/db-regulations/{db_reg.id}",
        json=update_data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert "m_regulation_ids" in content
    assert m_reg1.id in content["m_regulation_ids"]
    assert m_reg2.id in content["m_regulation_ids"]

    # Clean up
    crud.db_regulation.remove(db, id=db_reg.id)
    db.commit()
    crud.m_regulation.remove(db, id=m_reg1.id)
    db.commit()
    crud.m_regulation.remove(db, id=m_reg2.id)
    db.commit()
    crud.m_law.remove(db, id=law.id)
    db.commit()
