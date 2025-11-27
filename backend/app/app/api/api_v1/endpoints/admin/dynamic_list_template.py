from typing import Any, Optional

from app import crud, models, schemas
from app.api import deps
from app.api.helpers import get_object_or_404
from app.constant.enum import TemplateStatus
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
    status: Optional[str] = None,
    country_code: Optional[str] = None,
    q: Optional[str] = None,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Retrieve dynamic list templates.

    Args:
        q: Search query for name, overview, category, and label
        template_type: Filter by template type (free_default, free, paid)
        status: Filter by status (draft, published, unpublished)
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
        status=status,
        country_code=country_code,
        q=q,
    )
    total = crud.dynamic_list_template.count(
        db,
        category_id=category_id,
        template_type=template_type,
        status=status,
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
        # Check for duplicate extraction conditions
        duplicate = crud.dynamic_list_template.check_duplicate_conditions(
            db,
            country_code=template_in.country_code,
            law_ids=template_in.law_ids or [],
            regulation_ids=template_in.regulation_ids or [],
            dbt_types=template_in.dbt_types or [],
        )

        if duplicate:
            raise HTTPException(
                status_code=400,
                detail="抽出条件が全く同じテンプレートが既に存在します。"
            )

        template = crud.dynamic_list_template.create(db=db, obj_in=template_in)
        db.commit()
        return schemas.DynamicListTemplate.from_orm(template)
    except HTTPException:
        raise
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

    Note: Status cannot be changed back to 'draft' once it's been set
    to 'published' or 'unpublished'.
    """
    try:
        template = get_object_or_404(
            crud.dynamic_list_template.get_by_id,
            db,
            id,
            "Template not found"
        )

        # Validate status transition
        # Cannot go back to draft once published/unpublished
        if template_in.status is not None:
            current_status = template.status
            new_status = template_in.status

            if (
                current_status in [
                    TemplateStatus.PUBLISHED,
                    TemplateStatus.UNPUBLISHED
                ] and new_status == TemplateStatus.DRAFT
            ):
                raise HTTPException(
                    status_code=400,
                    detail=(
                        "Cannot change status back to 'draft' "
                        "once published or unpublished"
                    )
                )

        # Check for duplicate extraction conditions
        # Get the values to check (use existing values if not provided in update)
        check_country_code = (
            template_in.country_code
            if template_in.country_code is not None
            else template.country_code
        )
        check_law_ids = (
            template_in.law_ids
            if template_in.law_ids is not None
            else [law.id for law in template.laws]
        )
        check_regulation_ids = (
            template_in.regulation_ids
            if template_in.regulation_ids is not None
            else [reg.id for reg in template.regulations]
        )
        check_dbt_types = (
            template_in.dbt_types
            if template_in.dbt_types is not None
            else template.dbt_types or []
        )

        duplicate = crud.dynamic_list_template.check_duplicate_conditions(
            db,
            country_code=check_country_code,
            law_ids=check_law_ids,
            regulation_ids=check_regulation_ids,
            dbt_types=check_dbt_types,
            exclude_id=id,
        )

        if duplicate:
            raise HTTPException(
                status_code=400,
                detail="抽出条件が全く同じテンプレートが既に存在します。"
            )

        # Preserve law_ids, regulation_ids, and dbt_types
        # when status is published/unpublished
        # These fields cannot be modified once published or unpublished
        if template.status in [
            TemplateStatus.PUBLISHED,
            TemplateStatus.UNPUBLISHED
        ]:
            # Preserve existing law_ids if trying to modify
            if template_in.law_ids is not None:
                current_law_ids = sorted(
                    [law.id for law in template.laws]
                )
                new_law_ids = sorted(template_in.law_ids)
                if current_law_ids != new_law_ids:
                    # Ignore the modification and keep existing values
                    template_in.law_ids = current_law_ids

            # Preserve existing regulation_ids if trying to modify
            if template_in.regulation_ids is not None:
                current_regulation_ids = sorted(
                    [reg.id for reg in template.regulations]
                )
                new_regulation_ids = sorted(template_in.regulation_ids)
                if current_regulation_ids != new_regulation_ids:
                    # Ignore the modification and keep existing values
                    template_in.regulation_ids = current_regulation_ids

            # Preserve existing dbt_types if trying to modify
            if template_in.dbt_types is not None:
                current_dbt_types = sorted(template.dbt_types or [])
                new_dbt_types = sorted(template_in.dbt_types)
                if current_dbt_types != new_dbt_types:
                    # Ignore the modification and keep existing values
                    template_in.dbt_types = template.dbt_types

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
