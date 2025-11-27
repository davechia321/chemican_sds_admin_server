import uuid

import pytest
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.api.helpers import get_object_or_404
from app import crud, schemas


def test_get_object_or_404_found(db: Session) -> None:
    """Test get_object_or_404 returns object when found."""
    unique_id = str(uuid.uuid4())[:8]
    # Create a test label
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

    # Test that object is returned
    result = get_object_or_404(
        crud.dynamic_list_label.get_by_id,
        db,
        label.id,
        "Label not found"
    )

    assert result is not None
    assert result.id == label.id
    assert result.name_ja == label.name_ja


def test_get_object_or_404_not_found(db: Session) -> None:
    """Test get_object_or_404 raises 404 when object not found."""
    # Test with non-existent ID
    with pytest.raises(HTTPException) as exc_info:
        get_object_or_404(
            crud.dynamic_list_label.get_by_id,
            db,
            99999,
            "Label not found"
        )

    assert exc_info.value.status_code == 404
    assert exc_info.value.detail == "Label not found"


def test_get_object_or_404_custom_error_message(db: Session) -> None:
    """Test get_object_or_404 uses custom error message."""
    custom_message = "Custom error message"

    with pytest.raises(HTTPException) as exc_info:
        get_object_or_404(
            crud.dynamic_list_label.get_by_id,
            db,
            99999,
            custom_message
        )

    assert exc_info.value.status_code == 404
    assert exc_info.value.detail == custom_message


def test_get_object_or_404_with_category(db: Session) -> None:
    """Test get_object_or_404 works with different CRUD methods."""
    unique_id = str(uuid.uuid4())[:8]
    # Create a test category
    category = crud.dynamic_list_category.create(
        db=db,
        obj_in=schemas.DynamicListCategoryCreate(
            name_ja=f"Test Category {unique_id}",
            description="Test description",
            display_order=1,
        ),
    )
    db.commit()

    # Test with category
    result = get_object_or_404(
        crud.dynamic_list_category.get_by_id,
        db,
        category.id,
        "Category not found"
    )

    assert result is not None
    assert result.id == category.id
    assert result.name_ja == category.name_ja


def test_get_object_or_404_with_template(db: Session) -> None:
    """Test get_object_or_404 works with templates."""
    unique_id = str(uuid.uuid4())[:8]
    # Create dependencies
    category = crud.dynamic_list_category.create(
        db=db,
        obj_in=schemas.DynamicListCategoryCreate(
            name_ja=f"Test Category {unique_id}",
            display_order=1,
        ),
    )
    db.commit()

    # Create a test template
    template = crud.dynamic_list_template.create(
        db=db,
        obj_in=schemas.DynamicListTemplateCreate(
            name_ja=f"Test Template {unique_id}",
            category_ids=[category.id],
            country_code="JP",
            display_order=1,
        ),
    )
    db.commit()

    # Test with template
    result = get_object_or_404(
        crud.dynamic_list_template.get_by_id,
        db,
        template.id,
        "Template not found"
    )

    assert result is not None
    assert result.id == template.id
    assert result.name_ja == template.name_ja


def test_get_object_or_404_default_error_message(db: Session) -> None:
    """Test get_object_or_404 uses default error message when not provided."""
    with pytest.raises(HTTPException) as exc_info:
        get_object_or_404(
            crud.dynamic_list_label.get_by_id,
            db,
            99999
        )

    assert exc_info.value.status_code == 404
    assert exc_info.value.detail == "Object not found"
