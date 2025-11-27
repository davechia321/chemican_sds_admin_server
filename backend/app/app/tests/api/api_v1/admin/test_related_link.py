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
        "name_ja": f"Test Knowledge Center {unique_id}",
        "url": f"https://example.com/knowledge-{unique_id}",
        "type": "knowledge_center",
    }

    r = client.post(
        "/api/v1/admin/related-links",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["name_ja"] == data["name_ja"]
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
        "name_ja": f"Test Related Link {unique_id}",
        "url": f"https://example.com/related-{unique_id}",
        "type": "related",
    }

    r = client.post(
        "/api/v1/admin/related-links",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["name_ja"] == data["name_ja"]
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
        "name_ja": f"Test Related Link Uppercase {unique_id}",
        "url": f"https://example.com/uppercase-{unique_id}",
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
        "name_ja": f"Test Invalid Type {unique_id}",
        "url": f"https://example.com/invalid-{unique_id}",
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
            name_ja=f"Test Link 1 {unique_id}",
            url=f"https://example.com/1-{unique_id}",
            type="knowledge_center",
        ),
    )
    link2 = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name_ja=f"Test Link 2 {unique_id}",
            url=f"https://example.com/2-{unique_id}",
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
            name_ja=f"Test Knowledge {unique_id}",
            url=f"https://example.com/knowledge-{unique_id}",
            type="knowledge_center",
        ),
    )
    related_link = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name_ja=f"Test Related {unique_id}",
            url=f"https://example.com/related-{unique_id}",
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
            name_ja=f"Test {search_term} Link",
            url=f"https://example.com/normal-{unique_id}",
            type="related",
        ),
    )
    other_link = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name_ja=f"Other Link {unique_id}",
            url=f"https://example.com/other-{unique_id}",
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
            name_ja=f"Test Link {unique_id}",
            url=f"https://example.com/test-{unique_id}",
            type="knowledge_center",
        ),
    )
    db.commit()

    r = client.get(f"/api/v1/admin/related-links/{link.id}")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == link.id
    assert content["name_ja"] == link.name_ja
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
            name_ja=f"Original Name {unique_id}",
            url=f"https://example.com/original-{unique_id}",
            type="related",
        ),
    )
    db.commit()

    update_data = {
        "name_ja": f"Updated Name {unique_id}",
        "url": f"https://example.com/updated-{unique_id}",
        "type": "knowledge_center",
    }

    r = client.put(
        f"/api/v1/admin/related-links/{link.id}",
        json=update_data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == link.id
    assert content["name_ja"] == update_data["name_ja"]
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
            name_ja=f"Original Name {unique_id}",
            url=f"https://example.com/original-partial-{unique_id}",
            type="related",
        ),
    )
    db.commit()

    update_data = {
        "name_ja": f"Updated Name Only {unique_id}",
    }

    r = client.put(
        f"/api/v1/admin/related-links/{link.id}",
        json=update_data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == link.id
    assert content["name_ja"] == update_data["name_ja"]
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
            name_ja=f"To Delete {unique_id}",
            url=f"https://example.com/delete-{unique_id}",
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
                name_ja=f"Pagination Test {unique_id} {i}",
                url=f"https://example.com/page{i}-{unique_id}",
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


def test_create_duplicate_url(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test that creating a related link with duplicate URL fails."""
    unique_id = str(uuid.uuid4())[:8]
    url = f"https://example.com/unique-{unique_id}"

    # Create first link
    data1 = {
        "name_ja": f"First Link {unique_id}",
        "url": url,
        "type": "related",
    }
    r1 = client.post("/api/v1/admin/related-links", json=data1)
    assert r1.status_code == status.HTTP_200_OK

    # Try to create second link with same URL
    data2 = {
        "name_ja": f"Second Link {unique_id}",
        "url": url,  # Same URL as first link
        "type": "knowledge_center",
    }
    r2 = client.post("/api/v1/admin/related-links", json=data2)
    assert r2.status_code == status.HTTP_400_BAD_REQUEST
    assert "detail" in r2.json()
    # Error message should mention duplicate or that URL is already registered
    detail = r2.json()["detail"]
    assert "既に登録されています" in detail or url in detail


def test_update_to_duplicate_url(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test that updating a related link to a duplicate URL fails."""
    unique_id = str(uuid.uuid4())[:8]

    # Create first link
    link1 = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name_ja=f"First Link {unique_id}",
            url=f"https://example.com/first-{unique_id}",
            type="related",
        ),
    )

    # Create second link
    link2 = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name_ja=f"Second Link {unique_id}",
            url=f"https://example.com/second-{unique_id}",
            type="related",
        ),
    )
    db.commit()

    # Try to update second link to have same URL as first
    update_data = {
        "url": link1.url,  # Try to use first link's URL
    }
    r = client.put(f"/api/v1/admin/related-links/{link2.id}", json=update_data)
    assert r.status_code == status.HTTP_400_BAD_REQUEST
    assert "detail" in r.json()


def test_update_same_url_same_record(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test that updating a link with its own URL is allowed."""
    unique_id = str(uuid.uuid4())[:8]

    link = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name_ja=f"Test Link {unique_id}",
            url=f"https://example.com/test-{unique_id}",
            type="related",
        ),
    )
    db.commit()

    # Update name but keep same URL (should succeed)
    update_data = {
        "name_ja": f"Updated Name {unique_id}",
        "url": link.url,  # Keep the same URL
    }
    r = client.put(f"/api/v1/admin/related-links/{link.id}", json=update_data)
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["name_ja"] == update_data["name_ja"]
    assert content["url"] == link.url
