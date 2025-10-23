from typing import Any, Optional

from app import crud, models, schemas
from app.api import deps
from app.api.helpers import get_object_or_404
from fastapi import APIRouter, Depends, HTTPException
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
    is_admin: models.User = Depends(deps.is_admin),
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
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Create new dynamic list label.
    """
    try:
        label = crud.dynamic_list_label.create(db=db, obj_in=label_in)
        db.commit()
        return label
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{id}", response_model=schemas.DynamicListLabel)
def read_label(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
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
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Update a dynamic list label.
    """
    try:
        label = get_object_or_404(
            crud.dynamic_list_label.get_by_id,
            db,
            id,
            "Label not found"
        )
        updated = crud.dynamic_list_label.update(db=db, db_obj=label, obj_in=label_in)
        db.commit()
        return updated
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{id}", response_model=schemas.DynamicListLabel)
def delete_label(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Delete a dynamic list label.
    """
    try:
        label = get_object_or_404(
            crud.dynamic_list_label.get_by_id,
            db,
            id,
            "Label not found"
        )
        result = crud.dynamic_list_label.remove(db=db, id=id)
        db.commit()
        return result
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
