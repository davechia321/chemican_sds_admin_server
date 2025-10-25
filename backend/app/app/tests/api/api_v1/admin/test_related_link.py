import uuid

import pytest
from app import crud, schemas
from fastapi.testclient import TestClient
from fastapi import status
from sqlalchemy.orm import Session


def test_create_related_link_knowledge_center(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a related link with type knowledge_center."""
    unique_id = str(uuid.uuid4())[:8]
    data = {
        "name": f"Test Knowledge Center {unique_id}",
        "url": "https://example.com/knowledge",
        "type": "knowledge_center",
    }

    r = client.post(
        "/api/v1/admin/related-links",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["name"] == data["name"]
    assert content["url"] == data["url"]
    assert content["type"] == data["type"]
    assert "id" in content
    assert "created_at" in content
    assert "updated_at" in content


def test_create_related_link_related(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a related link with type related."""
    unique_id = str(uuid.uuid4())[:8]
    data = {
        "name": f"Test Related Link {unique_id}",
        "url": "https://example.com/related",
        "type": "related",
    }

    r = client.post(
        "/api/v1/admin/related-links",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["name"] == data["name"]
    assert content["url"] == data["url"]
    assert content["type"] == data["type"]


def test_create_related_link_uppercase_type(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a related link with uppercase type (should be converted to lowercase)."""
    unique_id = str(uuid.uuid4())[:8]
    data = {
        "name": f"Test Related Link Uppercase {unique_id}",
        "url": "https://example.com/uppercase",
        "type": "RELATED",
    }

    r = client.post(
        "/api/v1/admin/related-links",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["type"] == "related"  # Should be lowercase


def test_create_related_link_invalid_type(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test creating a related link with invalid type."""
    unique_id = str(uuid.uuid4())[:8]
    data = {
        "name": f"Test Invalid Type {unique_id}",
        "url": "https://example.com/invalid",
        "type": "invalid_type",
    }

    r = client.post(
        "/api/v1/admin/related-links",
        json=data,
    )

    assert r.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_read_related_links(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading related links list."""
    unique_id = str(uuid.uuid4())[:8]

    # Create test links
    link1 = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name=f"Test Link 1 {unique_id}",
            url="https://example.com/1",
            type="knowledge_center",
        ),
    )
    link2 = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name=f"Test Link 2 {unique_id}",
            url="https://example.com/2",
            type="related",
        ),
    )
    db.commit()

    r = client.get("/api/v1/admin/related-links")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert "total" in content
    assert "items" in content
    assert content["total"] >= 2

    # Check that our created links are in the results
    link_ids = [item["id"] for item in content["items"]]
    assert link1.id in link_ids
    assert link2.id in link_ids


def test_read_related_links_filter_by_type(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading related links filtered by type."""
    unique_id = str(uuid.uuid4())[:8]

    # Create test links
    knowledge_link = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name=f"Test Knowledge {unique_id}",
            url="https://example.com/knowledge",
            type="knowledge_center",
        ),
    )
    related_link = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name=f"Test Related {unique_id}",
            url="https://example.com/related",
            type="related",
        ),
    )
    db.commit()

    # Filter by knowledge_center
    r = client.get("/api/v1/admin/related-links?type=knowledge_center")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    knowledge_ids = [item["id"] for item in content["items"]]
    assert knowledge_link.id in knowledge_ids
    assert related_link.id not in knowledge_ids

    # Filter by related
    r = client.get("/api/v1/admin/related-links?type=related")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    related_ids = [item["id"] for item in content["items"]]
    assert related_link.id in related_ids
    assert knowledge_link.id not in related_ids


def test_read_related_links_search(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test searching related links by name or URL."""
    unique_id = str(uuid.uuid4())[:8]
    search_term = f"searchable_{unique_id}"

    # Create test links
    searchable_link = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name=f"Test {search_term} Link",
            url="https://example.com/normal",
            type="related",
        ),
    )
    other_link = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name=f"Other Link {unique_id}",
            url="https://example.com/other",
            type="related",
        ),
    )
    db.commit()

    r = client.get(f"/api/v1/admin/related-links?q={search_term}")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    result_ids = [item["id"] for item in content["items"]]
    assert searchable_link.id in result_ids
    assert other_link.id not in result_ids


def test_read_related_link_by_id(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading a single related link by ID."""
    unique_id = str(uuid.uuid4())[:8]

    link = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name=f"Test Link {unique_id}",
            url="https://example.com/test",
            type="knowledge_center",
        ),
    )
    db.commit()

    r = client.get(f"/api/v1/admin/related-links/{link.id}")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == link.id
    assert content["name"] == link.name
    assert content["url"] == link.url
    assert content["type"] == link.type


def test_read_related_link_not_found(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading a non-existent related link."""
    r = client.get("/api/v1/admin/related-links/999999")
    assert r.status_code == status.HTTP_404_NOT_FOUND


def test_update_related_link(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test updating a related link."""
    unique_id = str(uuid.uuid4())[:8]

    link = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name=f"Original Name {unique_id}",
            url="https://example.com/original",
            type="related",
        ),
    )
    db.commit()

    update_data = {
        "name": f"Updated Name {unique_id}",
        "url": "https://example.com/updated",
        "type": "knowledge_center",
    }

    r = client.put(
        f"/api/v1/admin/related-links/{link.id}",
        json=update_data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == link.id
    assert content["name"] == update_data["name"]
    assert content["url"] == update_data["url"]
    assert content["type"] == update_data["type"]


def test_update_related_link_partial(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test partially updating a related link."""
    unique_id = str(uuid.uuid4())[:8]

    link = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name=f"Original Name {unique_id}",
            url="https://example.com/original",
            type="related",
        ),
    )
    db.commit()

    update_data = {
        "name": f"Updated Name Only {unique_id}",
    }

    r = client.put(
        f"/api/v1/admin/related-links/{link.id}",
        json=update_data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == link.id
    assert content["name"] == update_data["name"]
    assert content["url"] == link.url  # Should remain unchanged
    assert content["type"] == link.type  # Should remain unchanged


def test_delete_related_link(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test deleting a related link."""
    unique_id = str(uuid.uuid4())[:8]

    link = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name=f"To Delete {unique_id}",
            url="https://example.com/delete",
            type="related",
        ),
    )
    db.commit()
    link_id = link.id

    r = client.delete(f"/api/v1/admin/related-links/{link_id}")
    assert r.status_code == status.HTTP_200_OK

    # Verify it's deleted
    r = client.get(f"/api/v1/admin/related-links/{link_id}")
    assert r.status_code == status.HTTP_404_NOT_FOUND


def test_delete_related_link_not_found(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test deleting a non-existent related link."""
    r = client.delete("/api/v1/admin/related-links/999999")
    assert r.status_code == status.HTTP_404_NOT_FOUND


def test_pagination(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test pagination of related links."""
    unique_id = str(uuid.uuid4())[:8]

    # Create multiple links
    for i in range(5):
        crud.related_link.create(
            db=db,
            obj_in=schemas.RelatedLinkCreate(
                name=f"Pagination Test {unique_id} {i}",
                url=f"https://example.com/page{i}",
                type="related",
            ),
        )
    db.commit()

    # Test first page
    r = client.get("/api/v1/admin/related-links?skip=0&limit=2")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert len(content["items"]) == 2

    # Test second page
    r = client.get("/api/v1/admin/related-links?skip=2&limit=2")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert len(content["items"]) == 2
