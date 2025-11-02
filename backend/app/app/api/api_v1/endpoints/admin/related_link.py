from typing import Any, Optional

from app import crud, models, schemas
from app.api import deps
from app.api.helpers import get_object_or_404
from app.constant.enum import RelatedLinkType
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

router = APIRouter()


@router.get(
    "",
    response_model=schemas.RelatedLinksWithTotal,
)
def read_related_links(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    type: Optional[RelatedLinkType] = None,
    q: Optional[str] = None,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Retrieve related links.
    """
    links = crud.related_link.get_multi(db, skip=skip, limit=limit, type=type, q=q)
    total = crud.related_link.count(db, type=type, q=q)
    return {"total": total, "items": links}


@router.post("", response_model=schemas.RelatedLink)
def create_related_link(
    *,
    db: Session = Depends(deps.get_db),
    link_in: schemas.RelatedLinkCreate,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Create new related link.
    """
    try:
        link = crud.related_link.create(db=db, obj_in=link_in)
        db.commit()
        return link
    except IntegrityError as e:
        db.rollback()
        error_msg = str(e.orig)
        if "uq_related_link_url" in error_msg or "duplicate key" in error_msg.lower():
            raise HTTPException(
                status_code=400,
                detail=f"A related link with URL '{link_in.url}' already exists"
            )
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{id}", response_model=schemas.RelatedLink)
def read_related_link(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Get related link by ID.
    """
    return get_object_or_404(
        crud.related_link.get_by_id,
        db,
        id,
        "Related link not found"
    )


@router.put("/{id}", response_model=schemas.RelatedLink)
def update_related_link(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    link_in: schemas.RelatedLinkUpdate,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Update a related link.
    """
    try:
        link = get_object_or_404(
            crud.related_link.get_by_id,
            db,
            id,
            "Related link not found"
        )
        updated = crud.related_link.update(db=db, db_obj=link, obj_in=link_in)
        db.commit()
        return updated
    except HTTPException:
        raise
    except IntegrityError as e:
        db.rollback()
        error_msg = str(e.orig)
        if "uq_related_link_url" in error_msg or "duplicate key" in error_msg.lower():
            url = link_in.url if link_in.url else "specified"
            raise HTTPException(
                status_code=400,
                detail=f"A related link with URL '{url}' already exists"
            )
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{id}", response_model=schemas.RelatedLink)
def delete_related_link(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    is_admin: models.User = Depends(deps.is_admin),
) -> Any:
    """
    Delete a related link.
    """
    try:
        link = get_object_or_404(
            crud.related_link.get_by_id,
            db,
            id,
            "Related link not found"
        )
        result = crud.related_link.remove(db=db, id=id)
        db.commit()
        return result
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
