from typing import Any, Optional

from app import crud, schemas
from app.api import deps
from app.api.helpers import get_object_or_404
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

router = APIRouter()


@router.get(
    "/",
    response_model=schemas.DynamicListLabelsWithTotal,
)
def read_labels(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    type: Optional[str] = None,
    q: Optional[str] = None,
) -> Any:
    """
    Retrieve dynamic list labels.
    """
    labels = crud.dynamic_list_label.get_multi(db, skip=skip, limit=limit, type=type, q=q)
    total = crud.dynamic_list_label.count(db, type=type, q=q)
    return {"total": total, "items": labels}


@router.post("/", response_model=schemas.DynamicListLabel)
def create_label(
    *,
    db: Session = Depends(deps.get_db),
    label_in: schemas.DynamicListLabelCreate,
) -> Any:
    """
    Create new dynamic list label.
    """
    label = crud.dynamic_list_label.create(db=db, obj_in=label_in)
    return label


@router.get("/{id}", response_model=schemas.DynamicListLabel)
def read_label(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
) -> Any:
    """
    Get dynamic list label by ID.
    """
    return get_object_or_404(
        crud.dynamic_list_label.get_by_id,
        db,
        id,
        "Label not found"
    )


@router.put("/{id}", response_model=schemas.DynamicListLabel)
def update_label(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    label_in: schemas.DynamicListLabelUpdate,
) -> Any:
    """
    Update a dynamic list label.
    """
    label = get_object_or_404(
        crud.dynamic_list_label.get_by_id,
        db,
        id,
        "Label not found"
    )
    return crud.dynamic_list_label.update(db=db, db_obj=label, obj_in=label_in)


@router.delete("/{id}", response_model=schemas.DynamicListLabel)
def delete_label(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
) -> Any:
    """
    Delete a dynamic list label.
    """
    label = get_object_or_404(
        crud.dynamic_list_label.get_by_id,
        db,
        id,
        "Label not found"
    )
    return crud.dynamic_list_label.remove(db=db, id=id)
