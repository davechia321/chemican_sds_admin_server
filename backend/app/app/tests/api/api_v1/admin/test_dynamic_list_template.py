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
def test_categories(db: Session):
    """Create multiple test categories."""
    unique_id = str(uuid.uuid4())[:8]
    categories = []
    for i in range(3):
        category = crud.dynamic_list_category.create(
            db=db,
            obj_in=schemas.DynamicListCategoryCreate(
                name=f"Test Category {i} {unique_id}",
                description=f"Test category {i} description",
                display_order=i + 1,
            ),
        )
        categories.append(category)
    db.commit()
    return categories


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
        "category_ids": [test_category.id],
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
    assert content["category_ids"] == data["category_ids"]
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
            category_ids=[test_category.id],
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
            category_ids=[test_category.id],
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
            category_ids=[test_category.id],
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
            category_ids=[test_category.id],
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
        "category_ids": [test_category.id],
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
            category_ids=[test_category.id],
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
            category_ids=[test_category.id],
            country_code="JP",
            display_order=1,
        ),
    )
    template2 = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Template 2 {unique_id}",
            category_ids=[category2.id],
            country_code="JP",
            display_order=2,
        ),
    )
    db.commit()

    r = client.get(f"/api/v1/admin/dynamiclist-templates?category_id={test_category.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert all(test_category.id in item["category_ids"] for item in content["items"])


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
            category_ids=[test_category.id],
            country_code="JP",
            is_free=True,
            display_order=1,
        ),
    )
    crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Paid Template {unique_id}",
            category_ids=[test_category.id],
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
            category_ids=[test_category.id],
            country_code="JP",
            display_order=1,
        ),
    )
    crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"US Template {unique_id}",
            category_ids=[test_category.id],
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
                category_ids=[test_category.id],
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


@pytest.fixture
def test_related_links(db: Session):
    """Create test related links."""
    unique_id = str(uuid.uuid4())[:8]
    knowledge_link = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name=f"Test Knowledge Link {unique_id}",
            url="https://example.com/knowledge",
            type="knowledge_center",
        ),
    )
    related_link = crud.related_link.create(
        db=db,
        obj_in=schemas.RelatedLinkCreate(
            name=f"Test Related Link {unique_id}",
            url="https://example.com/related",
            type="related",
        ),
    )
    db.commit()
    return {"knowledge": knowledge_link, "related": related_link}


def test_create_template_with_related_links(
    client: TestClient,
    db: Session,
    test_category,
    test_related_links,
    request_as_admin,
) -> None:
    """Test creating a template with related_link_ids."""
    unique_id = str(uuid.uuid4())[:8]
    data = {
        "name": f"Test Template with Links {unique_id}",
        "overview": "Test overview",
        "category_ids": [test_category.id],
        "related_link_ids": [test_related_links["knowledge"].id, test_related_links["related"].id],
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
    assert "related_link_objects" in content
    assert len(content["related_link_objects"]) == 2

    # Verify the related link objects contain expected data
    link_ids = [link["id"] for link in content["related_link_objects"]]
    assert test_related_links["knowledge"].id in link_ids
    assert test_related_links["related"].id in link_ids


def test_create_template_with_multiple_categories(
    client: TestClient,
    db: Session,
    test_categories,
    test_labels,
    request_as_admin,
) -> None:
    """Test creating a template with multiple categories."""
    unique_id = str(uuid.uuid4())[:8]
    category_ids = [cat.id for cat in test_categories]
    
    data = {
        "name": f"Multi-Category Template {unique_id}",
        "overview": "Template with multiple categories",
        "category_ids": category_ids,
        "label_ids": [test_labels["law"].id],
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
    assert set(content["category_ids"]) == set(category_ids)
    assert len(content["categories"]) == 3
    assert "id" in content


def test_update_template_add_related_links(
    client: TestClient,
    db: Session,
    test_category,
    test_related_links,
    request_as_admin,
) -> None:
    """Test adding related links to an existing template."""
    unique_id = str(uuid.uuid4())[:8]

    # Create template without related links
    template = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Template without links {unique_id}",
            overview="Test overview",
            category_ids=[test_category.id],
            country_code="JP",
            is_free=True,
            display_order=1,
        ),
    )
    db.commit()

    # Update to add related links
    update_data = {
        "related_link_ids": [test_related_links["knowledge"].id],
    }

    r = client.put(
        f"/api/v1/admin/dynamiclist-templates/{template.id}",
        json=update_data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert "related_link_objects" in content
    assert len(content["related_link_objects"]) == 1
    assert content["related_link_objects"][0]["id"] == test_related_links["knowledge"].id


def test_update_template_add_categories(
    client: TestClient,
    db: Session,
    test_categories,
    test_labels,
    request_as_admin,
) -> None:
    """Test updating a template to add more categories."""
    unique_id = str(uuid.uuid4())[:8]
    # Create template with single category
    template = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Single Category Template {unique_id}",
            overview="Test overview",
            category_ids=[test_categories[0].id],
            label_ids=[test_labels["law"].id],
            country_code="JP",
            display_order=1,
        ),
    )
    db.commit()

    # Update to have all three categories
    category_ids = [cat.id for cat in test_categories]
    data = {
        "name": template.name,
        "category_ids": category_ids,
    }

    r = client.put(
        f"/api/v1/admin/dynamiclist-templates/{template.id}",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert set(content["category_ids"]) == set(category_ids)
    assert len(content["categories"]) == 3


def test_update_template_replace_related_links(
    client: TestClient,
    db: Session,
    test_category,
    test_related_links,
    request_as_admin,
) -> None:
    """Test replacing related links in a template."""
    unique_id = str(uuid.uuid4())[:8]

    # Create template with one related link
    template = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Template with one link {unique_id}",
            overview="Test overview",
            category_ids=[test_category.id],
            related_link_ids=[test_related_links["knowledge"].id],
            country_code="JP",
            is_free=True,
            display_order=1,
        ),
    )
    db.commit()

    # Update to replace with different related link
    update_data = {
        "related_link_ids": [test_related_links["related"].id],
    }

    r = client.put(
        f"/api/v1/admin/dynamiclist-templates/{template.id}",
        json=update_data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert "related_link_objects" in content
    assert len(content["related_link_objects"]) == 1
    assert content["related_link_objects"][0]["id"] == test_related_links["related"].id


def test_update_template_remove_categories(
    client: TestClient,
    db: Session,
    test_categories,
    test_labels,
    request_as_admin,
) -> None:
    """Test updating a template to remove categories."""
    unique_id = str(uuid.uuid4())[:8]
    category_ids = [cat.id for cat in test_categories]
    
    # Create template with all categories
    template = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Multi Category Template {unique_id}",
            overview="Test overview",
            category_ids=category_ids,
            label_ids=[test_labels["law"].id],
            country_code="JP",
            display_order=1,
        ),
    )
    db.commit()

    # Update to have only first category
    data = {
        "name": template.name,
        "category_ids": [test_categories[0].id],
    }

    r = client.put(
        f"/api/v1/admin/dynamiclist-templates/{template.id}",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert content["category_ids"] == [test_categories[0].id]
    assert len(content["categories"]) == 1


def test_update_template_remove_related_links(
    client: TestClient,
    db: Session,
    test_category,
    test_related_links,
    request_as_admin,
) -> None:
    """Test removing all related links from a template."""
    unique_id = str(uuid.uuid4())[:8]

    # Create template with related links
    template = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Template with links {unique_id}",
            overview="Test overview",
            category_ids=[test_category.id],
            related_link_ids=[test_related_links["knowledge"].id, test_related_links["related"].id],
            country_code="JP",
            is_free=True,
            display_order=1,
        ),
    )
    db.commit()

    # Update to remove all related links
    update_data = {
        "related_link_ids": [],
    }

    r = client.put(
        f"/api/v1/admin/dynamiclist-templates/{template.id}",
        json=update_data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert "related_link_objects" in content
    assert len(content["related_link_objects"]) == 0


def test_update_template_replace_categories(
    client: TestClient,
    db: Session,
    test_categories,
    test_labels,
    request_as_admin,
) -> None:
    """Test updating a template to replace categories with different ones."""
    unique_id = str(uuid.uuid4())[:8]
    
    # Create template with first two categories
    template = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Template {unique_id}",
            overview="Test overview",
            category_ids=[test_categories[0].id, test_categories[1].id],
            label_ids=[test_labels["law"].id],
            country_code="JP",
            display_order=1,
        ),
    )
    db.commit()

    # Update to have last two categories
    data = {
        "name": template.name,
        "category_ids": [test_categories[1].id, test_categories[2].id],
    }

    r = client.put(
        f"/api/v1/admin/dynamiclist-templates/{template.id}",
        json=data,
    )

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    assert set(content["category_ids"]) == {test_categories[1].id, test_categories[2].id}
    assert len(content["categories"]) == 2


def test_read_template_with_related_links(
    client: TestClient,
    db: Session,
    test_category,
    test_related_links,
    request_as_admin,
) -> None:
    """Test that reading a template returns related_link_objects properly."""
    unique_id = str(uuid.uuid4())[:8]

    # Create template with related links
    template = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Template with links {unique_id}",
            overview="Test overview",
            category_id=test_category.id,
            related_link_ids=[test_related_links["knowledge"].id],
=======
    assert set(content["category_ids"]) == {test_categories[1].id, test_categories[2].id}
    assert len(content["categories"]) == 2


def test_filter_by_category_with_multiple_categories(
    client: TestClient,
    db: Session,
    test_categories,
    request_as_admin,
) -> None:
    """Test filtering templates when they belong to multiple categories."""
    unique_id = str(uuid.uuid4())[:8]
    
    # Create template that belongs to categories 0 and 1
    template1 = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Template 1 {unique_id}",
            category_ids=[test_categories[0].id, test_categories[1].id],
            country_code="JP",
            display_order=1,
        ),
    )
    
    # Create template that belongs only to category 2
    template2 = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Template 2 {unique_id}",
            category_ids=[test_categories[2].id],
            country_code="JP",
            display_order=2,
        ),
    )
    db.commit()

    # Filter by category 0 - should return template1
    r = client.get(f"/api/v1/admin/dynamiclist-templates?category_id={test_categories[0].id}")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    template_ids = [item["id"] for item in content["items"]]
    assert template1.id in template_ids
    assert template2.id not in template_ids

    # Filter by category 2 - should return template2
    r = client.get(f"/api/v1/admin/dynamiclist-templates?category_id={test_categories[2].id}")
    assert r.status_code == status.HTTP_200_OK
    content = r.json()
    template_ids = [item["id"] for item in content["items"]]
    assert template2.id in template_ids
    assert template1.id not in template_ids


def test_template_with_empty_categories(
    client: TestClient,
    db: Session,
    test_labels,
    request_as_admin,
) -> None:
    """Test creating a template with empty categories list."""
    unique_id = str(uuid.uuid4())[:8]
    
    data = {
        "name": f"No Category Template {unique_id}",
        "overview": "Template without categories",
        "category_ids": [],
        "label_ids": [test_labels["law"].id],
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
    assert content["category_ids"] == []
    assert content["categories"] == []


def test_read_template_with_multiple_categories(
    client: TestClient,
    db: Session,
    test_categories,
    test_labels,
    request_as_admin,
) -> None:
    """Test reading a template that has multiple categories."""
    unique_id = str(uuid.uuid4())[:8]
    category_ids = [cat.id for cat in test_categories]
    
    template = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Multi-Category Template {unique_id}",
            overview="Test overview",
            category_ids=category_ids,
            label_ids=[test_labels["law"].id, test_labels["business"].id],
>>>>>>> dae223dc (Refactor dynamic list template code and add comprehensive tests)
            country_code="JP",
            is_free=True,
            display_order=1,
        ),
    )
    db.commit()

<<<<<<< HEAD
    # Read the template
=======
>>>>>>> dae223dc (Refactor dynamic list template code and add comprehensive tests)
    r = client.get(f"/api/v1/admin/dynamiclist-templates/{template.id}")

    assert r.status_code == status.HTTP_200_OK
    content = r.json()
<<<<<<< HEAD
    assert "related_link_objects" in content
    assert len(content["related_link_objects"]) == 1

    # Verify related link object structure
    link = content["related_link_objects"][0]
    assert "id" in link
    assert "name" in link
    assert "url" in link
    assert "type" in link
    assert link["id"] == test_related_links["knowledge"].id
    assert link["name"] == test_related_links["knowledge"].name


def test_delete_template_removes_junction_records(
    client: TestClient,
    db: Session,
    test_category,
    test_related_links,
    request_as_admin,
) -> None:
    """Test that deleting a template removes junction table records."""
    unique_id = str(uuid.uuid4())[:8]

    # Create template with related links
    template = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name=f"Template to delete {unique_id}",
            overview="Test overview",
            category_id=test_category.id,
            related_link_ids=[test_related_links["knowledge"].id],
            country_code="JP",
            is_free=True,
            display_order=1,
        ),
    )
    db.commit()
    template_id = template.id

    # Delete the template
    r = client.delete(f"/api/v1/admin/dynamiclist-templates/{template_id}")

    assert r.status_code == status.HTTP_200_OK

    # Verify template is deleted
    deleted_template = crud.dynamic_list_template.get_by_id(db=db, id=template_id)
    assert deleted_template is None

    # Verify related link still exists (should not be cascade deleted)
    related_link = crud.related_link.get_by_id(db=db, id=test_related_links["knowledge"].id)
    assert related_link is not None
=======
    assert content["id"] == template.id
    assert set(content["category_ids"]) == set(category_ids)
    assert len(content["categories"]) == 3
    # Verify all category names are present
    category_names = [cat.name for cat in test_categories]
    assert set(content["categories"]) == set(category_names)
>>>>>>> dae223dc (Refactor dynamic list template code and add comprehensive tests)
