from typing import Any, Optional

from app import crud, schemas
from app.api import deps
from app.api.helpers import get_object_or_404
from fastapi import APIRouter, Depends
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
) -> Any:
    """
    Create new dynamic list category.
    """
    category = crud.dynamic_list_category.create(db=db, obj_in=category_in)
    return category


@router.get("/{id}", response_model=schemas.DynamicListCategory)
def read_category(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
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
) -> Any:
    """
    Update a dynamic list category.
    """
    category = get_object_or_404(
        crud.dynamic_list_category.get_by_id,
        db,
        id,
        "Category not found"
    )
    return crud.dynamic_list_category.update(
        db=db, db_obj=category, obj_in=category_in
    )


@router.delete("/{id}", response_model=schemas.DynamicListCategory)
def delete_category(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
) -> Any:
    """
    Delete a dynamic list category.
    """
    category = get_object_or_404(
        crud.dynamic_list_category.get_by_id,
        db,
        id,
        "Category not found"
    )
    return crud.dynamic_list_category.remove(db=db, id=id)
