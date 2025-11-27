import uuid

import pytest
from app import crud, schemas
from fastapi.testclient import TestClient
from fastapi import status
from sqlalchemy.orm import Session


def test_create_category(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a dynamic list category."""
    unique_id = str(uuid.uuid4())[:8]
    data = {
        "name_ja": f"Test Category {unique_id}",
        "description": "Test description",
        "display_order": 1,
    }

    r = client.post(
        "/api/v1/admin/dynamiclist-categories",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["name_ja"] == data["name_ja"]
    assert content["description"] == data["description"]
    assert content["display_order"] == data["display_order"]
    assert "id" in content


def test_read_categories(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading dynamic list categories."""
    unique_id = str(uuid.uuid4())[:8]
    # Create test categories
    category1 = crud.dynamic_list_category.create(
        db=db,
        obj_in=schemas.DynamicListCategoryCreate(
            name_ja=f"Category 1 {unique_id}",
            description="Description 1",
            display_order=2,
        ),
    )
    category2 = crud.dynamic_list_category.create(
        db=db,
        obj_in=schemas.DynamicListCategoryCreate(
            name_ja=f"Category 2 {unique_id}",
            description="Description 2",
            display_order=1,
        ),
    )
    db.commit()

    r = client.get("/api/v1/admin/dynamiclist-categories")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["total"] >= 2
    assert len(content["items"]) >= 2

    # Check that categories are sorted by display_order
    items = content["items"]
    display_orders = [item["display_order"] for item in items]
    assert display_orders == sorted(display_orders)


def test_read_category_by_id(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading a specific category by ID."""
    unique_id = str(uuid.uuid4())[:8]
    category = crud.dynamic_list_category.create(
        db=db,
        obj_in=schemas.DynamicListCategoryCreate(
            name_ja=f"Test Category {unique_id}",
            description="Test description",
            display_order=1,
        ),
    )
    db.commit()

    r = client.get(f"/api/v1/admin/dynamiclist-categories/{category.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == category.id
    assert content["name_ja"] == category.name_ja
    assert content["description"] == category.description


def test_read_category_not_found(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading a non-existent category returns 404."""
    r = client.get("/api/v1/admin/dynamiclist-categories/99999")

    assert r.status_code == status.HTTP_404_NOT_FOUND
    assert r.json()["detail"] == "Category not found"


def test_update_category(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test updating a dynamic list category."""
    unique_id = str(uuid.uuid4())[:8]
    category = crud.dynamic_list_category.create(
        db=db,
        obj_in=schemas.DynamicListCategoryCreate(
            name_ja=f"Original Category {unique_id}",
            description="Original description",
            display_order=1,
        ),
    )
    db.commit()

    data = {
        "name_ja": f"Updated Category {unique_id}",
        "description": "Updated description",
        "display_order": 5,
    }

    r = client.put(
        f"/api/v1/admin/dynamiclist-categories/{category.id}",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == category.id
    assert content["name_ja"] == data["name_ja"]
    assert content["description"] == data["description"]
    assert content["display_order"] == data["display_order"]


def test_update_category_not_found(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test updating a non-existent category returns 404."""
    data = {
        "name_ja": "Updated Category",
        "description": "Updated description",
    }

    r = client.put(
        "/api/v1/admin/dynamiclist-categories/99999",
        json=data,
    )

    assert r.status_code == status.HTTP_404_NOT_FOUND
    assert r.json()["detail"] == "Category not found"


def test_delete_category(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test deleting a dynamic list category."""
    unique_id = str(uuid.uuid4())[:8]
    category = crud.dynamic_list_category.create(
        db=db,
        obj_in=schemas.DynamicListCategoryCreate(
            name_ja=f"Test Category {unique_id}",
            description="Test description",
            display_order=1,
        ),
    )
    db.commit()

    r = client.delete(f"/api/v1/admin/dynamiclist-categories/{category.id}")

    assert r.status_code == status.HTTP_200_OK

    # Verify category is deleted
    deleted_category = crud.dynamic_list_category.get_by_id(db=db, id=category.id)
    assert deleted_category is None


def test_delete_category_not_found(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test deleting a non-existent category returns 404."""
    r = client.delete("/api/v1/admin/dynamiclist-categories/99999")

    assert r.status_code == status.HTTP_404_NOT_FOUND
    assert r.json()["detail"] == "Category not found"


def test_search_categories(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test searching categories by name or description."""
    unique_id = str(uuid.uuid4())[:8]
    crud.dynamic_list_category.create(
        db=db,
        obj_in=schemas.DynamicListCategoryCreate(
            name_ja=f"Searchable Category {unique_id}",
            description="Unique description",
            display_order=1,
        ),
    )
    crud.dynamic_list_category.create(
        db=db,
        obj_in=schemas.DynamicListCategoryCreate(
            name_ja=f"Other Category {unique_id}",
            description="Other description",
            display_order=2,
        ),
    )
    db.commit()

    r = client.get("/api/v1/admin/dynamiclist-categories?q=Searchable")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["total"] >= 1
    assert any("Searchable" in item["name_ja"] for item in content["items"])


def test_pagination(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test pagination of categories."""
    unique_id = str(uuid.uuid4())[:8]
    # Create multiple categories
    for i in range(5):
        crud.dynamic_list_category.create(
            db=db,
            obj_in=schemas.DynamicListCategoryCreate(
                name_ja=f"Category {i} {unique_id}",
                description=f"Description {i}",
                display_order=i,
            ),
        )
    db.commit()

    # Test with limit
    r = client.get("/api/v1/admin/dynamiclist-categories?limit=2")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert len(content["items"]) == 2
    assert content["total"] >= 5

    # Test with skip
    r = client.get("/api/v1/admin/dynamiclist-categories?skip=2&limit=2")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert len(content["items"]) == 2
