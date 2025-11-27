import uuid

import pytest
from app import crud, schemas
from fastapi.testclient import TestClient
from fastapi import status
from sqlalchemy.orm import Session


def test_create_label(
    client: TestClient,
    db: Session,
    create_superuser,
    request_as_admin,
) -> None:
    """Test creating a dynamic list label."""
    unique_id = str(uuid.uuid4())[:8]
    data = {
        "name_ja": f"Test Label {unique_id}",
        "type": "law",
        "description": "Test description",
        "display_order": 1,
    }

    r = client.post(
        "/api/v1/admin/dynamiclist-labels",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["name_ja"] == data["name_ja"]
    assert content["type"] == data["type"]
    assert content["description"] == data["description"]
    assert content["display_order"] == data["display_order"]
    assert "id" in content


def test_read_labels(
    client: TestClient,
    db: Session,
    create_superuser,
    request_as_admin,
) -> None:
    """Test reading dynamic list labels."""
    unique_id = str(uuid.uuid4())[:8]
    # Create test labels
    label1 = crud.dynamic_list_label.create(
        db=db,
        obj_in=schemas.DynamicListLabelCreate(
            name_ja=f"Label 1 {unique_id}",
            type="law",
            description="Description 1",
            display_order=2,
        ),
    )
    label2 = crud.dynamic_list_label.create(
        db=db,
        obj_in=schemas.DynamicListLabelCreate(
            name_ja=f"Label 2 {unique_id}",
            type="business",
            description="Description 2",
            display_order=1,
        ),
    )
    db.commit()

    r = client.get("/api/v1/admin/dynamiclist-labels")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["total"] >= 2
    assert len(content["items"]) >= 2

    # Check that labels are sorted by display_order
    items = content["items"]
    display_orders = [item["display_order"] for item in items]
    assert display_orders == sorted(display_orders)


def test_read_label_by_id(
    client: TestClient,
    db: Session,
    create_superuser,
    request_as_admin,
) -> None:
    """Test reading a specific label by ID."""
    unique_id = str(uuid.uuid4())[:8]
    label = crud.dynamic_list_label.create(
        db=db,
        obj_in=schemas.DynamicListLabelCreate(
            name_ja=f"Test Label {unique_id}",
            type="law",
            description="Test description",
            display_order=1,
        ),
    )
    db.commit()

    r = client.get(f"/api/v1/admin/dynamiclist-labels/{label.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == label.id
    assert content["name_ja"] == label.name_ja
    assert content["type"] == label.type


def test_read_label_not_found(
    client: TestClient,
    db: Session,
    create_superuser,
    request_as_admin,
) -> None:
    """Test reading a non-existent label returns 404."""
    r = client.get("/api/v1/admin/dynamiclist-labels/99999")

    assert r.status_code == status.HTTP_404_NOT_FOUND
    assert r.json()["detail"] == "Label not found"


def test_update_label(
    client: TestClient,
    db: Session,
    create_superuser,
    request_as_admin,
) -> None:
    """Test updating a dynamic list label."""
    unique_id = str(uuid.uuid4())[:8]
    label = crud.dynamic_list_label.create(
        db=db,
        obj_in=schemas.DynamicListLabelCreate(
            name_ja=f"Original Label {unique_id}",
            type="law",
            description="Original description",
            display_order=1,
        ),
    )
    db.commit()

    data = {
        "name_ja": f"Updated Label {unique_id}",
        "type": "business",
        "description": "Updated description",
        "display_order": 5,
    }

    r = client.put(
        f"/api/v1/admin/dynamiclist-labels/{label.id}",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == label.id
    assert content["name_ja"] == data["name_ja"]
    assert content["type"] == data["type"]
    assert content["description"] == data["description"]
    assert content["display_order"] == data["display_order"]


def test_update_label_not_found(
    client: TestClient,
    db: Session,
    create_superuser,
    request_as_admin,
) -> None:
    """Test updating a non-existent label returns 404."""
    data = {
        "name_ja": "Updated Label",
        "type": "law",
    }

    r = client.put(
        "/api/v1/admin/dynamiclist-labels/99999",
        json=data,
    )

    assert r.status_code == status.HTTP_404_NOT_FOUND
    assert r.json()["detail"] == "Label not found"


def test_delete_label(
    client: TestClient,
    db: Session,
    create_superuser,
    request_as_admin,
) -> None:
    """Test deleting a dynamic list label."""
    unique_id = str(uuid.uuid4())[:8]
    label = crud.dynamic_list_label.create(
        db=db,
        obj_in=schemas.DynamicListLabelCreate(
            name_ja=f"Test Label {unique_id}",
            type="law",
            description="Test description",
            display_order=1,
        ),
    )
    db.commit()

    r = client.delete(f"/api/v1/admin/dynamiclist-labels/{label.id}")

    assert r.status_code == status.HTTP_200_OK

    # Verify label is deleted
    deleted_label = crud.dynamic_list_label.get_by_id(db=db, id=label.id)
    assert deleted_label is None


def test_delete_label_not_found(
    client: TestClient,
    db: Session,
    create_superuser,
    request_as_admin,
) -> None:
    """Test deleting a non-existent label returns 404."""
    r = client.delete("/api/v1/admin/dynamiclist-labels/99999")

    assert r.status_code == status.HTTP_404_NOT_FOUND
    assert r.json()["detail"] == "Label not found"


def test_filter_labels_by_type(
    client: TestClient,
    db: Session,
    create_superuser,
    request_as_admin,
) -> None:
    """Test filtering labels by type."""
    unique_id = str(uuid.uuid4())[:8]
    crud.dynamic_list_label.create(
        db=db,
        obj_in=schemas.DynamicListLabelCreate(
            name_ja=f"Law Label {unique_id}",
            type="law",
            display_order=1,
        ),
    )
    crud.dynamic_list_label.create(
        db=db,
        obj_in=schemas.DynamicListLabelCreate(
            name_ja=f"Business Label {unique_id}",
            type="business",
            display_order=2,
        ),
    )
    db.commit()

    r = client.get("/api/v1/admin/dynamiclist-labels?type=law")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert all(item["type"] == "law" for item in content["items"])


def test_search_labels(
    client: TestClient,
    db: Session,
    create_superuser,
    request_as_admin,
) -> None:
    """Test searching labels by name or description."""
    unique_id = str(uuid.uuid4())[:8]
    crud.dynamic_list_label.create(
        db=db,
        obj_in=schemas.DynamicListLabelCreate(
            name_ja=f"Searchable Label {unique_id}",
            type="law",
            description="Unique description",
            display_order=1,
        ),
    )
    crud.dynamic_list_label.create(
        db=db,
        obj_in=schemas.DynamicListLabelCreate(
            name_ja=f"Other Label {unique_id}",
            type="business",
            description="Other description",
            display_order=2,
        ),
    )
    db.commit()

    r = client.get("/api/v1/admin/dynamiclist-labels?q=Searchable")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["total"] >= 1
    assert any("Searchable" in item["name_ja"] for item in content["items"])


def test_pagination(
    client: TestClient,
    db: Session,
    create_superuser,
    request_as_admin,
) -> None:
    """Test pagination of labels."""
    unique_id = str(uuid.uuid4())[:8]
    # Create multiple labels
    for i in range(5):
        crud.dynamic_list_label.create(
            db=db,
            obj_in=schemas.DynamicListLabelCreate(
                name_ja=f"Label {i} {unique_id}",
                type="law" if i % 2 == 0 else "business",
                description=f"Description {i}",
                display_order=i,
            ),
        )
    db.commit()

    # Test with limit
    r = client.get("/api/v1/admin/dynamiclist-labels?limit=2")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert len(content["items"]) == 2
    assert content["total"] >= 5

    # Test with skip
    r = client.get("/api/v1/admin/dynamiclist-labels?skip=2&limit=2")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert len(content["items"]) == 2
