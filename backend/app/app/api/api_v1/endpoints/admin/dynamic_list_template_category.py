from typing import Any, Optional

from app import crud, models, schemas
from app.api import deps
from app.api.helpers import get_object_or_404
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

router = APIRouter()


@router.get(
    "/",
    response_model=schemas.DynamicListCategoriesWithTotal,
)
def read_categories(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    q: Optional[str] = None,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Retrieve dynamic list categories.
    """
    categories = crud.dynamic_list_category.get_multi(
        db, skip=skip, limit=limit, q=q
    )
    total = crud.dynamic_list_category.count(db, q=q)
    return {"total": total, "items": categories}


@router.post("/", response_model=schemas.DynamicListCategory)
def create_category(
    *,
    db: Session = Depends(deps.get_db),
    category_in: schemas.DynamicListCategoryCreate,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Create new dynamic list category.
    """
    try:
        category = crud.dynamic_list_category.create(db=db, obj_in=category_in)
        db.commit()
        return category
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{id}", response_model=schemas.DynamicListCategory)
def read_category(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Get dynamic list category by ID.
    """
    return get_object_or_404(
        crud.dynamic_list_category.get_by_id,
        db,
        id,
        "Category not found"
    )


@router.put("/{id}", response_model=schemas.DynamicListCategory)
def update_category(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    category_in: schemas.DynamicListCategoryUpdate,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Update a dynamic list category.
    """
    try:
        category = get_object_or_404(
            crud.dynamic_list_category.get_by_id,
            db,
            id,
            "Category not found"
        )
        updated = crud.dynamic_list_category.update(
            db=db, db_obj=category, obj_in=category_in
        )
        db.commit()
        return updated
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{id}", response_model=schemas.DynamicListCategory)
def delete_category(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Delete a dynamic list category.
    """
    try:
        category = get_object_or_404(
            crud.dynamic_list_category.get_by_id,
            db,
            id,
            "Category not found"
        )
        result = crud.dynamic_list_category.remove(db=db, id=id)
        db.commit()
        return result
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
