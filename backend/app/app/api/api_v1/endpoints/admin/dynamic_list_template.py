from typing import Any, Optional

from app import crud, models, schemas
from app.api import deps
from app.api.helpers import get_object_or_404
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

router = APIRouter()


@router.get(
    "",
    response_model=schemas.DynamicListTemplatesWithTotal,
)
def read_templates(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    category_id: Optional[int] = None,
    template_type: Optional[str] = None,
    country_code: Optional[str] = None,
    q: Optional[str] = None,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Retrieve dynamic list templates.

    Args:
        q: Search query for name, overview, category, and label
        template_type: Filter by template type (free_default, free, paid)
        country_code: Filter by country code (e.g., JP, US)
        category_id: Filter by category ID
        skip: Number of items to skip for pagination
        limit: Maximum number of items to return

    Returns:
        DynamicListTemplatesWithTotal: List of templates with total count
    """
    templates = crud.dynamic_list_template.get_multi(
        db,
        skip=skip,
        limit=limit,
        category_id=category_id,
        template_type=template_type,
        country_code=country_code,
        q=q,
    )
    total = crud.dynamic_list_template.count(
        db,
        category_id=category_id,
        template_type=template_type,
        country_code=country_code,
        q=q,
    )
    # Convert templates using from_orm
    templates_converted = [
        schemas.DynamicListTemplate.from_orm(t) for t in templates
    ]
    return {"total": total, "items": templates_converted}


@router.post("", response_model=schemas.DynamicListTemplate)
def create_template(
    *,
    db: Session = Depends(deps.get_db),
    template_in: schemas.DynamicListTemplateCreate,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Create new dynamic list template.
    """
    try:
        template = crud.dynamic_list_template.create(db=db, obj_in=template_in)
        db.commit()
        return schemas.DynamicListTemplate.from_orm(template)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{id}", response_model=schemas.DynamicListTemplate)
def read_template(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Get dynamic list template by ID.
    """
    template = get_object_or_404(
        crud.dynamic_list_template.get_by_id,
        db,
        id,
        "Template not found"
    )
    return schemas.DynamicListTemplate.from_orm(template)


@router.put("/{id}", response_model=schemas.DynamicListTemplate)
def update_template(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    template_in: schemas.DynamicListTemplateUpdate,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Update a dynamic list template.
    """
    try:
        template = get_object_or_404(
            crud.dynamic_list_template.get_by_id,
            db,
            id,
            "Template not found"
        )
        template = crud.dynamic_list_template.update(
            db=db, db_obj=template, obj_in=template_in
        )
        db.commit()
        return schemas.DynamicListTemplate.from_orm(template)
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        print(f"Error updating template: {e}")
        print(traceback.format_exc())
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{id}", response_model=schemas.DynamicListTemplate)
def delete_template(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Delete a dynamic list template.
    """
    try:
        template = get_object_or_404(
            crud.dynamic_list_template.get_by_id,
            db,
            id,
            "Template not found"
        )
        # Serialize before deletion to avoid lazy loading issues
        response = schemas.DynamicListTemplate.from_orm(template)
        crud.dynamic_list_template.remove(db=db, id=id)
        db.commit()
        return response
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
