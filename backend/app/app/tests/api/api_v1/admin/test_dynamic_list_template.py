import uuid

import pytest
from app import crud, schemas
from fastapi.testclient import TestClient
from fastapi import status
from sqlalchemy.orm import Session


@pytest.fixture
def test_category(db: Session):
    """Create a test category."""
    unique_id = str(uuid.uuid4())[:8]
    category = crud.dynamic_list_category.create(
        db=db,
        obj_in=schemas.DynamicListCategoryCreate(
            name=f"Test Category {unique_id}",
            description="Test category description",
            display_order=1,
        ),
    )
    db.commit()
    return category


@pytest.fixture
def test_labels(db: Session):
    """Create test labels."""
    unique_id = str(uuid.uuid4())[:8]
    law_label = crud.dynamic_list_label.create(
        db=db,
        obj_in=schemas.DynamicListLabelCreate(
            name=f"Test Law Label {unique_id}",
            type="law",
            description="Test law label",
            display_order=1,
        ),
    )
    business_label = crud.dynamic_list_label.create(
        db=db,
        obj_in=schemas.DynamicListLabelCreate(
            name=f"Test Business Label {unique_id}",
            type="business",
            description="Test business label",
            display_order=2,
        ),
    )
    db.commit()
    return {"law": law_label, "business": business_label}


def test_create_template(
    client: TestClient,
    db: Session,
    test_category,
    test_labels,
    request_as_admin,
) -> None:
    """Test creating a dynamic list template."""
    unique_id = str(uuid.uuid4())[:8]
    data = {
        "name": f"Test Template {unique_id}",
        "overview": "Test overview",
        "category_id": test_category.id,
        "label_ids": [test_labels["law"].id, test_labels["business"].id],
        "country_code": "JP",
        "is_free": True,
        "display_order": 1,
    }

    r = client.post(
        "/api/v1/admin/dynamiclist-templates",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["name"] == data["name"]
    assert content["overview"] == data["overview"]
    assert content["category_id"] == data["category_id"]
    assert content["country_code"] == data["country_code"]
    assert content["is_free"] == data["is_free"]
    assert content["display_order"] == data["display_order"]
    assert "id" in content
    assert "law_tags" in content
    assert "business_tags" in content
    assert "labels" in content


def test_read_templates(
    client: TestClient,
    db: Session,
    test_category,
    test_labels,
    request_as_admin,
) -> None:
    """Test reading dynamic list templates."""
    unique_id = str(uuid.uuid4())[:8]
    # Create test templates
    template1 = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Template 1 {unique_id}",
            overview="Overview 1",
            category_id=test_category.id,
            label_ids=[test_labels["law"].id],
            country_code="JP",
            is_free=True,
            display_order=2,
        ),
    )
    template2 = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Template 2 {unique_id}",
            overview="Overview 2",
            category_id=test_category.id,
            label_ids=[test_labels["business"].id],
            country_code="US",
            is_free=False,
            display_order=1,
        ),
    )
    db.commit()

    r = client.get("/api/v1/admin/dynamiclist-templates")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["total"] >= 2
    assert len(content["items"]) >= 2

    # Check that templates are sorted by display_order
    items = content["items"]
    display_orders = [item["display_order"] for item in items]
    assert display_orders == sorted(display_orders)


def test_read_template_by_id(
    client: TestClient,
    db: Session,
    test_category,
    test_labels,
    request_as_admin,
) -> None:
    """Test reading a specific template by ID."""
    unique_id = str(uuid.uuid4())[:8]
    template = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Test Template {unique_id}",
            overview="Test overview",
            category_id=test_category.id,
            label_ids=[test_labels["law"].id],
            country_code="JP",
            is_free=True,
            display_order=1,
        ),
    )
    db.commit()

    r = client.get(f"/api/v1/admin/dynamiclist-templates/{template.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == template.id
    assert content["name"] == template.name
    assert content["overview"] == template.overview
    assert "law_tags" in content
    assert "business_tags" in content


def test_read_template_not_found(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test reading a non-existent template returns 404."""
    r = client.get("/api/v1/admin/dynamiclist-templates/99999")

    assert r.status_code == status.HTTP_404_NOT_FOUND
    assert r.json()["detail"] == "Template not found"


def test_update_template(
    client: TestClient,
    db: Session,
    test_category,
    test_labels,
    request_as_admin,
) -> None:
    """Test updating a dynamic list template."""
    unique_id = str(uuid.uuid4())[:8]
    template = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Original Template {unique_id}",
            overview="Original overview",
            category_id=test_category.id,
            label_ids=[test_labels["law"].id],
            country_code="JP",
            is_free=True,
            display_order=1,
        ),
    )
    db.commit()

    data = {
        "name": f"Updated Template {unique_id}",
        "overview": "Updated overview",
        "category_id": test_category.id,
        "label_ids": [test_labels["business"].id],
        "country_code": "US",
        "is_free": False,
        "display_order": 5,
    }

    r = client.put(
        f"/api/v1/admin/dynamiclist-templates/{template.id}",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["id"] == template.id
    assert content["name"] == data["name"]
    assert content["overview"] == data["overview"]
    assert content["country_code"] == data["country_code"]
    assert content["is_free"] == data["is_free"]
    assert content["display_order"] == data["display_order"]
    # Verify from_orm is working by checking custom fields
    assert "law_tags" in content
    assert "business_tags" in content
    assert "labels" in content


def test_update_template_not_found(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test updating a non-existent template returns 404."""
    data = {
        "name": "Updated Template",
        "overview": "Updated overview",
    }

    r = client.put(
        "/api/v1/admin/dynamiclist-templates/99999",
        json=data,
    )

    assert r.status_code == status.HTTP_404_NOT_FOUND
    assert r.json()["detail"] == "Template not found"


def test_delete_template(
    client: TestClient,
    db: Session,
    test_category,
    test_labels,
    request_as_admin,
) -> None:
    """Test deleting a dynamic list template."""
    unique_id = str(uuid.uuid4())[:8]
    template = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Test Template {unique_id}",
            overview="Test overview",
            category_id=test_category.id,
            label_ids=[test_labels["law"].id],
            country_code="JP",
            is_free=True,
            display_order=1,
        ),
    )
    db.commit()

    r = client.delete(f"/api/v1/admin/dynamiclist-templates/{template.id}")

    assert r.status_code == status.HTTP_200_OK

    # Verify template is deleted
    deleted_template = crud.dynamic_list_template.get_by_id(db=db, id=template.id)
    assert deleted_template is None


def test_delete_template_not_found(
    client: TestClient,
    db: Session,
    request_as_admin,
) -> None:
    """Test deleting a non-existent template returns 404."""
    r = client.delete("/api/v1/admin/dynamiclist-templates/99999")

    assert r.status_code == status.HTTP_404_NOT_FOUND
    assert r.json()["detail"] == "Template not found"


def test_filter_templates_by_category(
    client: TestClient,
    db: Session,
    test_category,
    test_labels,
    request_as_admin,
) -> None:
    """Test filtering templates by category."""
    unique_id = str(uuid.uuid4())[:8]
    category2 = crud.dynamic_list_category.create(
        db=db,
        obj_in=schemas.DynamicListCategoryCreate(
            name=f"Category 2 {unique_id}",
            display_order=2,
        ),
    )

    template1 = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Template 1 {unique_id}",
            category_id=test_category.id,
            country_code="JP",
            display_order=1,
        ),
    )
    template2 = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Template 2 {unique_id}",
            category_id=category2.id,
            country_code="JP",
            display_order=2,
        ),
    )
    db.commit()

    r = client.get(f"/api/v1/admin/dynamiclist-templates?category_id={test_category.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert all(item["category_id"] == test_category.id for item in content["items"])


def test_filter_templates_by_is_free(
    client: TestClient,
    db: Session,
    test_category,
    request_as_admin,
) -> None:
    """Test filtering templates by is_free flag."""
    unique_id = str(uuid.uuid4())[:8]
    crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Free Template {unique_id}",
            category_id=test_category.id,
            country_code="JP",
            is_free=True,
            display_order=1,
        ),
    )
    crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Paid Template {unique_id}",
            category_id=test_category.id,
            country_code="JP",
            is_free=False,
            display_order=2,
        ),
    )
    db.commit()

    r = client.get("/api/v1/admin/dynamiclist-templates?is_free=true")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert all(item["is_free"] is True for item in content["items"])


def test_filter_templates_by_country_code(
    client: TestClient,
    db: Session,
    test_category,
    request_as_admin,
) -> None:
    """Test filtering templates by country code."""
    unique_id = str(uuid.uuid4())[:8]
    crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"JP Template {unique_id}",
            category_id=test_category.id,
            country_code="JP",
            display_order=1,
        ),
    )
    crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"US Template {unique_id}",
            category_id=test_category.id,
            country_code="US",
            display_order=2,
        ),
    )
    db.commit()

    r = client.get("/api/v1/admin/dynamiclist-templates?country_code=JP")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert all(item["country_code"] == "JP" for item in content["items"])


def test_pagination(
    client: TestClient,
    db: Session,
    test_category,
    request_as_admin,
) -> None:
    """Test pagination of templates."""
    unique_id = str(uuid.uuid4())[:8]
    # Create multiple templates
    for i in range(5):
        crud.dynamic_list_template.create(
            db=db,
            obj_in=schemas.DynamicListTemplateCreate(
                name=f"Template {i} {unique_id}",
                category_id=test_category.id,
                country_code="JP",
                display_order=i,
            ),
        )
    db.commit()

    # Test with limit
    r = client.get("/api/v1/admin/dynamiclist-templates?limit=2")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert len(content["items"]) == 2
    assert content["total"] >= 5

    # Test with skip
    r = client.get("/api/v1/admin/dynamiclist-templates?skip=2&limit=2")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert len(content["items"]) == 2
